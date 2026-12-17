import sys
import logging
import time
from pathlib import Path
 
import pandas as pd
 
 
# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
 
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
 
 
from app.ai_service import AIServiceError, generate_summary
 
 
# File paths
INPUT_FILE = PROJECT_ROOT / "data" / "customer_feedback.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "batch_analysis.csv"
LOGS_DIR = PROJECT_ROOT / "logs"
 
 
# Create required directories
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)
 
 
# Logging configuration
logging.basicConfig(
    filename=LOGS_DIR / "batch_processor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
 
logger = logging.getLogger(__name__)
 
 
def process_batch(batch_size: int = 5) -> pd.DataFrame:
    if batch_size < 1:
        raise ValueError("batch_size must be greater than zero.")
 
    # Check input file
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )
 
    # Read cleaned feedback
    df = pd.read_csv(INPUT_FILE)
 
    required_columns = [
        "product_name",
        "Rate",
        "Review",
        "Summary",
        "Sentiment"
    ]
 
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]
 
    if missing_columns:
        raise ValueError(
            f"Missing CSV columns: {missing_columns}"
        )
 
    # Process a small batch
    batch = df.head(batch_size).copy()
 
    results = []
 
    for position, (index, row) in enumerate(batch.iterrows()):
 
        feedback = f"""
Product: {row['product_name']}
Rating: {row['Rate']}
Review: {row['Review']}
Summary: {row['Summary']}
"""
 
        logger.info("Processing record %s", index)
 
        try:
            analysis = generate_summary(feedback)
        except AIServiceError:
            logger.exception(
                "Record %s failed",
                index
            )
            raise
 
        results.append({
            "product_name": row["product_name"],
            "rating": row["Rate"],
            "review": row["Review"],
            "actual_sentiment": row["Sentiment"],
            "ai_sentiment": analysis["sentiment"],
            "positive_points": "; ".join(analysis["positive_points"]),
            "negative_points": "; ".join(analysis["negative_points"]),
            "suggested_improvement": analysis["suggested_improvement"]
        })

        logger.info("Record %s completed", index)
 
        # Controlled pacing between API requests
        if position < len(batch) - 1:
            time.sleep(2)
 
    # Save results
    result_df = pd.DataFrame(
        results,
        columns=[
            "product_name",
            "rating",
            "review",
            "actual_sentiment",
            "ai_sentiment",
            "positive_points",
            "negative_points",
            "suggested_improvement"
        ]
    )
 
    result_df.to_csv(OUTPUT_FILE, index=False)
 
    print("\nBATCH PROCESSING COMPLETED")
    print("Records processed:", len(results))
    print("Output file:", OUTPUT_FILE)
 
    print("\nResults:")
 
    print(
        result_df[
            ["actual_sentiment", "ai_sentiment"]
        ].to_string(index=False)
    )
 
    return result_df

 
if __name__ == "__main__":
    process_batch(batch_size=5)
 