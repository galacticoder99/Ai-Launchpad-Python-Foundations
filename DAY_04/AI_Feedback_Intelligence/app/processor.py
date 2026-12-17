
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "customer_feedback.csv"

def inspect_feedback():
    df = pd.read_csv(DATA_FILE)

    print("\nDATASET OVERVIEW")
    print("=" * 40)

    print("Shape:", df.shape)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    print("\nSentiment distribution:")
    print(df["Sentiment"].value_counts())

    print("\nRating distribution:")
    print(df["Rate"].value_counts().sort_index())

    print("\nReview examples:")
    print(df[["Review", "Summary", "Sentiment"]].head(5))

if __name__ == "__main__":
    inspect_feedback()
