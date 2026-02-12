import os
import sqlite3
import pandas as pd
from sentiment_analysis import get_sentiment

def test_system_integrity():

    # Simple test to check if pipeline can run end-to-end
    print("1. Testing Sentiment Logic...")
    test_comments = [
        {"text": "I love CeraVe! It has transformed my skin.", "expected": "positive"},
        {"text": "This product is terrible. It made my skin worse.", "expected": "negative"},
        ]
    for comment in test_comments:
        score = get_sentiment(comment['text'])
        actual = "positive" if score[0] > 0 else ("negative" if score[0] < 0 else "neutral")
        if actual == comment['expected']:
            print(f"✓ PASS: Comment: '{comment['text']}' | Expected: {comment['expected']} | Actual: {actual}")
        else:
            print(f"✗ FAIL: Comment: '{comment['text']}' | Expected: {comment['expected']} | Actual: {actual}")
            raise ValueError("Sentiment analysis logic failed.")
        

    # Testting database connection and export
    print("\n2. Testing Database Connection and Export...")
    db_name = "data/results/skincare_comments.db"

    if os.path.exists(db_name):
        conn = sqlite3.connect(db_name)
        # checking if we actually have data across diff brands
        df = pd.read_sql_query("SELECT brand, count(*) as count FROM comments GROUP BY brand", conn)
        # the column names are 'brand' and 'count' as per the SQL query
        conn.close()

        if not df.empty:
            for index, row in df.iterrows(): # .iterrows() to loop through rows instead of columns
                print(f"✓ PASS: Found {row['count']} comments for brand: {row['brand']}")
        else:
            print("✗ FAIL: Database exists but no 'comments' table.")
    else:
        print("✗ FAIL: Database file does not exist.")

if __name__ == "__main__":
    test_system_integrity()
    print("\nPipeline test completed.")
        