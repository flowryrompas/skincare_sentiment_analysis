import pandas as pd
import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# download necessary NLP assets
nltk.download('stopwords')
nltk.download('wordnet')

def clean_text(text):
    if not isinstance(text, str):
        return ""  
    
    # 1. Lowercase
    text = text.lower()
    # 2. Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    # 3. Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # 4. Remove numbers
    text = re.sub(r'\d+', '', text)
    # 5. Tokenisation & stopword removal
    stop_words = set(stopwords.words('english'))
    words = text.split()
    # 6. Lemmatisation (root word reduction)
    lemmatizer = WordNetLemmatizer()
    cleaned_words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]

    return " ".join(cleaned_words)

def process_file(input_path, output_path):

    # reads raw CSV, cleans it, and saves it
    print(f"Loading data from {input_path})")
    df = pd.read_csv(input_path)
    df = df.dropna(subset=['text']) # drop rows where text is missing
    # apply cleaning function to 'text' column
    print("Cleaning text (this may take a moment)...")
    df['clean_text'] = df['text'].apply(clean_text)

    # remove duplicates based on cleaned text
    df = df.drop_duplicates(subset=['clean_text'])

    # save to preprocessed folder
    df.to_csv(output_path, index=False)
    print(f"Preprocessing complete! Cleaned data saved to {output_path}")