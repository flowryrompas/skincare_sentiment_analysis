import pandas as pd
from textblob import TextBlob

def get_sentiment(text):
    # Use TextBlob to get the sentiment polarity of the text
    # returns a polarity score: -1 (negative) to +1 (positive)
    if not isinstance(text, str) or text == "":
        return 0.0, 0.0  # Neutral sentiment for non-string or empty inputs
    blob = TextBlob(text)
    return blob.sentiment.polarity, blob.sentiment.subjectivity

def analyse_file(input_path, output_path):
    print(f"Analysing sentiment for {input_path}...")
    df = pd.read_csv(input_path)

    # apply sentiment to the cleaned text column
    if 'clean_text' in df.columns:
        sentiments = df['clean_text'].apply(get_sentiment)
        df[['sentiment_score', 'subjectivity_score']] = pd.DataFrame(sentiments.tolist(), index=df.index)
        
        # add labels based on the scores for Tableau visualisations
        df['sentiment_label'] = df['sentiment_score'].apply(
            lambda x: 'Positive' if x > 0.1 else ('Negative' if x < -0.1 else 'Neutral'))
        
        df.to_csv(output_path, index=False)
        print(f"Sentiment analysis complete! Results saved to {output_path}")
    else:
        print("Error: 'clean_text' column not found in the input file. Please run the preprocessing step first.")



        