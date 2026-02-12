# Skincare Brand Sentiment Analysis Pipeline
**YouTube API Data Extraction & Tableau Dashboard**

## Project Overview
This project is an end-to-end data pipeline designed to analyse consumer sentiment for major skincare brands. It extracts real-world comments from YouTube reviews, processes the text using Natural Language Processing (NLP), and visualises the results in a Tableau dashboard.


---

## 🛠️ Technical Stack
* **Language:** Python 3.x
* **APIs:** YouTube Data API v3
* **Data Handling:** Pandas, SQLite3
* **NLP:** TextBlob, NLTK (Lemmatization & Stopwords)
* **Visualization:** Tableau  

---

## 📂 Project Structure
```
├── data/
│   ├── raw/                # Original YouTube API exports
│   ├── processed/          # Cleaned text data
│   └── results/            # Final SQLite DB and Tableau Excel file
├── src/                    # Source Code
│   ├── extract_youtube.py  # API connection and data scraping logic
│   ├── preprocess.py       # NLTK cleaning and lemmatization
│   ├── sentiment_analysis.py# TextBlob polarity scoring logic
│   └── main.py             # Pipeline orchestrator (Run this first)
├── tests/
│   └── test_pipeline.py    # Pipeline test
├── .env                    # API Keys (Excluded via .gitignore)
├── .gitignore              # Files excluded from Git
├── README.md               # Project documentation
├── requirements.txt        # Python dependencies
└── venv/                   # Local virtual environment
```

## Setup & Installation

### 1. Clone the Repository
Open your terminal and clone the project to your local machine:

```
git clone <your-repo-link>
cd skincare-sentiment-pipeline
```

### 2. Configure the Virtual Environment
Creating a virtual environment ensures that the project dependencies do not interfere with your global Python settings.

On Windows:
```
python -m venv venv
venv\Scripts\activate
```
On macOS / Linux:
```
python -m venv venv
source venv/bin/activate
```

### 3. Install Required Libraries
With the virtual environment activated, install the necessary packages using the requirements.txt file:
`pip install -r requirements.txt`

### 4. Set Up API Credentials
The pipeline uses a .env file to store sensitive API keys.
Create a file named .env in the root directory.
Add your YouTube Data API key:
`YOUTUBE_API_KEY=your_api_key_here`
Note: The .env file is included in .gitignore and will not be uploaded to version control.

## How to Run

### 1. Execute the Pipeline
To run the full end-to-end process (Extraction → Cleaning → Analysis → Export), run the orchestrator script from the root directory:
`python src/main.py`

### 2. Run System Validation
To ensure the sentiment logic is accurate and the file system is healthy, execute the test suite:
`python tests/test_pipeline.py`

### 3. Launch the Dashboard
Open the file in Tableau:
data/results/tableau_final_report.xlsx
View the dashboard: https://public.tableau.com/app/profile/flowry.rompas/viz/SkincareSentimentAnalysis/Dashboard1


## Key Features
- Modular Architecture
Organized using an src/ directory structure for production-standard code management, with a separate tests/ suite to ensure reliability.
- Automated Data Lifecycle
Includes a Clean & Run function that automatically purges old data folders before each execution to prevent cross-brand data contamination.
- NLP Text Normalization
Uses NLTK’s WordNetLemmatizer to reduce words to their base form (e.g., breaking, broke, breaks → break) for consistent sentiment scoring.
- Noise Reduction
Implements custom regex filtering to remove URLs, emojis, and special characters from YouTube comments prior to analysis.
- Sentiment Benchmarking
Leverages TextBlob polarity metrics to enable side-by-side comparison of consumer sentiment across three major skincare competitors.

---

## 📊 Visualization
The final analysis is presented in a **Tableau Packaged Workbook (.twbx)**.

* **File:** `tableau_dashboard.twbx`
* **Contents:** Side-by-side sentiment comparison, brand engagement, and key polarity markers for Kiehl's, Tatcha, Neutrogena, and The Ordinary.
* **Note:** This file includes the extracted data snapshot. To view the most recent live data from your own local run, refresh the data source within Tableau.
