import os
import pandas as pd
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from datetime import datetime
from dotenv import load_dotenv
import ssl
import httplib2


ssl._create_default_https_context = ssl._create_unverified_context # this is a workaround for SSL issues when connecting to the YouTube API. Use with caution in production environments.
load_dotenv()

def connect_youtube():
    # Establish connection to Youtube Data API
    api_key = os.getenv("YOUTUBE_API_KEY")

    if not api_key:
        print("Error: YOUTUBE_API_KEY not found. Check your .env file!")
        return None

    http_auth = httplib2.Http(disable_ssl_certificate_validation=True)
    # build function from the google api library
    return build("youtube", "v3", developerKey=api_key, static_discovery=False, http=http_auth)

def fetch_youtube_comments(video_id, limit=50):
    try:
        # Fetch youtube comments from a specific Youtube video
        youtube = connect_youtube()
        request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=limit,
        textFormat="plainText"
        )

        http_auth = httplib2.Http(disable_ssl_certificate_validation=True)
        response = request.execute(http=http_auth)
    
        comments_list = []
        for item in response['items']:
            comment = item['snippet']['topLevelComment']['snippet']
            comments_list.append({
                "source": "youtube",
                "author": comment['authorDisplayName'],
                "text": comment['textDisplay'],
                "likes": comment['likeCount'],
                "score": comment['likeCount'],
                "created_at": comment['publishedAt']
                })

        return pd.DataFrame(comments_list)
    except HttpError:
        return pd.DataFrame(columns=['source', 'author', 'text', 'likes', 'score', 'created_at']) 
        # just return an empty df so if there's an error with one video, pipeline will continue with the others

def get_video_ids_by_query(brand, max_results=5):
    youtube = connect_youtube()
    query = f"{brand} review -shorts" # tell youtube to exclude shorts 
    # search for videos by using keyword
    request = youtube.search().list(
        q=query,
        part="id",
        type="video",
        videoDuration="medium", # filters vids 4-20 mins
        maxResults=max_results
    )

    http_auth = httplib2.Http(disable_ssl_certificate_validation=True)
    response = request.execute(http=http_auth)

    # extract the ID from each search result 
    return [item['id']['videoId'] for item in response['items']]

# The code below is to test the extraction logic in isolation. 
# You can run this file directly to see if it successfully connects to the YouTube API
if __name__ == "__main__":
    SEARCH_QUERY = "ceraVe"
    print(f"Starting YouTube extraction for: {SEARCH_QUERY}...")
    
    try:
        video_ids = get_video_ids_by_query(SEARCH_QUERY, max_results=20)
        all_comments_df = pd.DataFrame()

        for video_id in video_ids:
            comments_df = fetch_youtube_comments(video_id, limit=150)
            all_comments_df = pd.concat([all_comments_df, comments_df], ignore_index=True)

        if not all_comments_df.empty:
            print(f"Successfully found {len(all_comments_df)} comments across {len(video_ids)} videos.")
            
            # Ensure folder exists
            os.makedirs("data/raw", exist_ok=True)
            
            date_str = datetime.now().strftime("%Y%m%d")
            filename = f"data/raw/{SEARCH_QUERY.lower()}_youtube_{date_str}.csv"
            all_comments_df.to_csv(filename, index=False)
            print(f"File saved to {filename}")
        else:
            print("No comments found.")
            
    except Exception as e:
        print(f"\nCRITICAL ERROR: {e}")
