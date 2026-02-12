import os, shutil
import pandas as pd
from datetime import datetime
import sqlite3

from extract_youtube import get_video_ids_by_query, fetch_youtube_comments
from preprocess import process_file
from sentiment_analysis import analyse_file

def save_to_database(df, db_name="data/results/skincare_comments.db"):
    conn = sqlite3.connect(db_name)
    # if table exists, append data so we keep data for all brands
    df.to_sql('comments', conn, if_exists='append', index=False)
    print(f"Data saved to database: {db_name}")

    conn.close()
    print(f"Successfully put data into database: {db_name}")

def export_db_to_excel(db_name="data/results/skincare_comments.db", excel_name="data/results/tableau_final.xlsx"):
    print(f"Exporting data from {db_name} to Excel file: {excel_name}...")
    conn = sqlite3.connect(db_name)
    # comments is the name of the table in the database
    df = pd.read_sql_query("SELECT * FROM comments", conn)
    # openpyxl: Python lib that allows you to read & write Excel files in .xlsx format
    df.to_excel(excel_name, index=False, engine='openpyxl')
    conn.close()
    print(f"Data successfully exported to Excel file: {excel_name}")

def run_skincare_pipeline(brand):
    # setup timestamps for file naming
    date_str = datetime.now().strftime("%Y%m%d")
    print(f"Starting skincare analysis pipeline for {brand} on {date_str}...")

    # defining folder paths
    raw_path = f"data/raw/{brand}_youtube_{date_str}.csv"
    clean_path = f"data/processed/{brand}_youtube_clean_{date_str}.csv"
    final_path = f"data/results/{brand}_youtube_final_sentiment_{date_str}.csv"

    # 1. Extraction
    print("\n--- STEP 1: EXTRACTION ---")
    video_ids = get_video_ids_by_query(brand, max_results=5)
    all_comments = []
    for id in video_ids:
        comments_df = fetch_youtube_comments(id, limit=50)
        all_comments.append(comments_df)

    full_raw_df = pd.concat(all_comments, ignore_index=True)
    full_raw_df['brand'] = brand # add brand column for easier filtering later
    full_raw_df['created_at'] = pd.to_datetime(full_raw_df['created_at']) # convert to datetime for easier analysis later
    full_raw_df.to_csv(raw_path, index=False)
    print(f"Extraction complete! Raw data saved to {raw_path}")

    # 2. Preprocessing
    print("\n--- STEP 2: PREPROCESSING ---")
    process_file(raw_path, clean_path)

    # 3. Sentiment Analysis
    print("\n--- STEP 3: SENTIMENT ANALYSIS ---")
    os.makedirs("data/results", exist_ok=True)
    analyse_file(clean_path, final_path)
    print(f"Pipeline complete! Final results saved to {final_path}")

    # 4. SQL Storage 
    final_df = pd.read_csv(final_path)
    save_to_database(final_df)
        
    
if __name__ == "__main__":
    
    # if already exists delete the database so we start fresh
    db_path = "data/results/skincare_comments.db"
    
    # Wipe and recreate all data directories in one go
    for folder in ["data/raw", "data/processed", "data/results"]:
        if os.path.exists(folder): shutil.rmtree(folder)
        os.makedirs(folder)
    
    brands = ["kiehl's", "tatcha", "nivea", "the ordinary"]
    for brand in brands:
        run_skincare_pipeline(brand)

    # finally, export to Excel for Tableau
    export_db_to_excel(db_path)
    