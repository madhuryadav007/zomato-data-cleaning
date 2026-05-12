# Zomato Data Cleaning Pipeline

A data engineering project that systematically cleans and transforms 
the Zomato restaurants dataset using Python and Pandas.

## What it does

- Loads raw Zomato dataset (9551 rows, 21 columns)
- Applies 8 systematic cleaning steps
- Generates a cleaned CSV, quality report, and visualisation charts
- Logs every step with timestamps

## Tech stack

- Python 3.11
- Pandas — data cleaning and transformation
- Matplotlib — bar charts and visualisations
- Seaborn — statistical visualisations
- Logging — pipeline observability

## Project structure

zomato-data-cleaning/
├── data/
│   └── zomato.csv           ← raw input
├── output/
│   ├── zomato_clean.csv     ← cleaned dataset
│   ├── cleaning_report.txt  ← quality report
│   └── charts.png           ← visualisations
├── src/
│   └── cleaner.py           ← main cleaning script
├── pipeline.log             ← auto-generated logs
├── requirements.txt
└── README.md

## How to run

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/zomato-data-cleaning.git
cd zomato-data-cleaning

# 2. Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
source venv/bin/activate       # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add the dataset
# Download zomato.csv from Kaggle:
# https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data
# Place it in the data/ folder

# 5. Run the pipeline
python src/cleaner.py
```

## Cleaning steps applied

| Step | Action | Reason |
|------|--------|--------|
| 1 | Remove duplicate rows | Avoid double counting |
| 2 | Standardise column names to snake_case | Consistency |
| 3 | Fill missing cuisine values with 'Unknown' | Avoid null errors |
| 4 | Convert aggregate_rating to numeric | Enable calculations |
| 5 | Standardise yes/no columns to Title Case | Consistency |
| 6 | Remove rows with negative votes | Invalid data |
| 7 | Add derived column rating_category | Business insight |
| 8 | Standardise city names to Title Case | Consistency |

## Key findings

- 9551 restaurants across multiple countries
- Most restaurants rated Average (3737) or Not Rated (2148)
- Only 301 restaurants rated Excellent
- 186 restaurants rated Poor

## Rating distribution

| Category | Count |
|----------|-------|
| Average | 3737 |
| Not Rated | 2148 |
| Good | 2100 |
| Very Good | 1079 |
| Excellent | 301 |
| Poor | 186 |