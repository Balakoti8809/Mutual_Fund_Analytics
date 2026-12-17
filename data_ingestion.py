import pandas as pd
from pathlib import Path

# Define project directories
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

# Create processed folder if it doesn't exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Get all CSV files
csv_files = sorted(RAW_DIR.glob("*.csv"))

print("=" * 70)
print("MUTUAL FUND ANALYTICS - DATA INGESTION")
print("=" * 70)

print(f"\nTotal CSV files found: {len(csv_files)}")

if len(csv_files) != 10:
    print("WARNING: Expected exactly 10 CSV files.")

# Dictionary to store datasets
datasets = {}

# Inspect each dataset
for file in csv_files:

    print("\n" + "=" * 70)
    print(f"DATASET: {file.name}")
    print("=" * 70)

    try:
        # Load CSV
        df = pd.read_csv(file)

        # Store dataset
        datasets[file.stem] = df

        # 1. Dataset dimensions
        print("\n1. SHAPE")
        print(df.shape)

        # 2. Column names
        print("\n2. COLUMN NAMES")
        print(df.columns.tolist())

        # 3. Data types
        print("\n3. DATA TYPES")
        print(df.dtypes)

        # 4. First five rows
        print("\n4. FIRST FIVE ROWS")
        print(df.head())

        # 5. Missing values
        print("\n5. MISSING VALUES")
        print(df.isnull().sum())

        # 6. Duplicate records
        print("\n6. DUPLICATE ROWS")
        print(df.duplicated().sum())

        # 7. Basic statistical summary
        print("\n7. STATISTICAL SUMMARY")
        print(df.describe(include="all").T)

        print("\nDataset loaded successfully!")

    except Exception as e:
        print(f"ERROR loading {file.name}: {e}")

# Final summary
print("\n" + "=" * 70)
print("DATA INGESTION SUMMARY")
print("=" * 70)

print("Successfully loaded datasets:", len(datasets))

for name, df in datasets.items():
    print(f"{name}: {df.shape}")

print("\nData ingestion completed!")