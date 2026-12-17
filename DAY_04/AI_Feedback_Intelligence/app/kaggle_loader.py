import shutil
from pathlib import Path

import truststore

truststore.inject_into_ssl()

import kagglehub
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Existing project data folder
DATA_FOLDER = PROJECT_ROOT / "data"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

# Final destination
DESTINATION = DATA_FOLDER / "customer_feedback.csv"

# Flipkart Kaggle dataset
DATASET = "niraliivaghani/flipkart-product-customer-reviews-dataset"

print("Connecting to Kaggle...")

# Retrieve dataset
dataset_path = Path(kagglehub.dataset_download(DATASET))

print("Dataset retrieved successfully.")

# Locate CSV files
csv_files = list(dataset_path.rglob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV file found in Kaggle dataset.")

print("\nAvailable CSV files:")
for file in csv_files:
    print("-", file.name)

# Load the first CSV
source_file = csv_files[0]

df = pd.read_csv(source_file)

# Copy dataset into our project data folder
shutil.copy2(source_file, DESTINATION)

print("\nDATASET CONNECTED SUCCESSFULLY")
print("Original rows and columns:", df.shape)
print("Columns:", df.columns.tolist())
print("Saved to:", DESTINATION)

print("\nFirst five records:")
print(df.head().to_string())