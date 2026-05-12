import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("pipeline.log")
    ]
)

def load_data(filepath):
    logging.info(f"Loading data from {filepath}")
    df = pd.read_csv(filepath, encoding='latin-1')
    logging.info(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def clean(df):
    report = []
    logging.info("Starting cleaning...")

    # 1. Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)
    report.append(f"Step 1: Removed {removed} duplicate rows")
    logging.info(report[-1])

    # 2. Standardise column names
    df.columns = (df.columns
                  .str.strip()
                  .str.lower()
                  .str.replace(' ', '_'))
    report.append("Step 2: Standardised column names to snake_case")
    logging.info(report[-1])

    # 3. Fill missing cuisines
    before_null = df['cuisines'].isnull().sum()
    df['cuisines'] = df['cuisines'].fillna('Unknown')
    report.append(f"Step 3: Filled {before_null} missing cuisine values with 'Unknown'")
    logging.info(report[-1])

    # 4. Clean aggregate_rating
    df['aggregate_rating'] = pd.to_numeric(
        df['aggregate_rating'], errors='coerce')
    df['aggregate_rating'] = df['aggregate_rating'].fillna(0.0)
    report.append("Step 4: Converted aggregate_rating to numeric, filled nulls with 0")
    logging.info(report[-1])

    # 5. Standardise yes/no columns
    yes_no_cols = ['has_table_booking', 'has_online_delivery',
                   'is_delivering_now', 'switch_to_order_menu']
    for col in yes_no_cols:
        df[col] = df[col].str.strip().str.title()
    report.append(f"Step 5: Standardised {len(yes_no_cols)} yes/no columns to Title Case")
    logging.info(report[-1])

    # 6. Remove rows where votes is negative
    before = len(df)
    df = df[df['votes'] >= 0]
    report.append(f"Step 6: Removed {before - len(df)} rows with negative votes")
    logging.info(report[-1])

    # 7. Add rating category column
    def categorise_rating(r):
        if r == 0:    return 'Not Rated'
        elif r < 2.5: return 'Poor'
        elif r < 3.5: return 'Average'
        elif r < 4.0: return 'Good'
        elif r < 4.5: return 'Very Good'
        else:         return 'Excellent'

    df['rating_category'] = df['aggregate_rating'].apply(categorise_rating)
    report.append("Step 7: Added derived column 'rating_category'")
    logging.info(report[-1])

    # 8. Standardise city names
    df['city'] = df['city'].str.strip().str.title()
    report.append("Step 8: Standardised city names to Title Case")
    logging.info(report[-1])

    logging.info(f"Cleaning done. Final shape: {df.shape}")
    return df, report

def save_report(report, df_before, df_after):
    with open('output/cleaning_report.txt', 'w') as f:
        f.write("DATA CLEANING REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        f.write(f"Rows before: {len(df_before)}\n")
        f.write(f"Rows after:  {len(df_after)}\n")
        f.write(f"Columns before: {len(df_before.columns)}\n")
        f.write(f"Columns after:  {len(df_after.columns)}\n\n")
        f.write("STEPS APPLIED:\n")
        f.write("-" * 40 + "\n")
        for step in report:
            f.write(f"{step}\n")
    logging.info("Saved: output/cleaning_report.txt")

def save_charts(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Chart 1: Rating category distribution
    rating_counts = df['rating_category'].value_counts()
    axes[0].bar(rating_counts.index, rating_counts.values, color='steelblue')
    axes[0].set_title('Restaurant Rating Distribution')
    axes[0].set_xlabel('Rating Category')
    axes[0].set_ylabel('Count')
    axes[0].tick_params(axis='x', rotation=45)

    # Chart 2: Top 10 cities by restaurant count
    top_cities = df['city'].value_counts().head(10)
    axes[1].barh(top_cities.index, top_cities.values, color='coral')
    axes[1].set_title('Top 10 Cities by Restaurant Count')
    axes[1].set_xlabel('Number of Restaurants')

    plt.tight_layout()
    plt.savefig('output/charts.png', dpi=150, bbox_inches='tight')
    logging.info("Saved: output/charts.png")

def run():
    logging.info("=== Cleaning pipeline started ===")
    start = datetime.now()

    df_raw = load_data("data/zomato.csv")
    df_clean, report = clean(df_raw)

    df_clean.to_csv("output/zomato_clean.csv", index=False)
    logging.info("Saved: output/zomato_clean.csv")

    save_report(report, df_raw, df_clean)
    save_charts(df_clean)

    duration = (datetime.now() - start).total_seconds()
    logging.info(f"=== Pipeline completed in {duration:.2f}s ===")

    print("\n--- CLEANING SUMMARY ---")
    print(f"Rows before: {len(df_raw)}")
    print(f"Rows after:  {len(df_clean)}")
    print(f"Columns after: {len(df_clean.columns)}")
    print(f"\nMissing values after cleaning:")
    print(df_clean.isnull().sum()[df_clean.isnull().sum() > 0])
    print("\nRating category breakdown:")
    print(df_clean['rating_category'].value_counts())

if __name__ == "__main__":
    run()