
# ==========================================
# E-COMMERCE DATA VALIDATION
# Project: E-Commerce Business Intelligence
# ==========================================

import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_PATH = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_PATH / "data" / "raw"
PROCESSED_PATH = BASE_PATH / "data" / "processed"


# ==========================================
# 2. DATASET VALIDATION FUNCTION
# ==========================================

def validate_dataset(filename, raw_filename, primary_key):

    print("\n" + "=" * 50)
    print(f"VALIDATING: {filename}")
    print("=" * 50)

    raw_file = RAW_PATH / raw_filename
    processed_file = PROCESSED_PATH / filename

    # Check whether files exist
    if not raw_file.exists():
        print("FAILED: Original dataset not found:", raw_file)
        return

    if not processed_file.exists():
        print("FAILED: Processed dataset not found:", processed_file)
        return

    # Load datasets
    original = pd.read_csv(raw_file)
    cleaned = pd.read_csv(processed_file)

    # Row count validation
    print("\nOriginal rows:", len(original))
    print("Processed rows:", len(cleaned))

    if len(original) == len(cleaned):
        print("Row count validation: PASSED")
    else:
        print("Row count validation: FAILED")

    # Primary key validation
    if primary_key not in cleaned.columns:
        print("Primary key validation: FAILED")
        print("Missing column:", primary_key)
        return

    duplicate_keys = cleaned[primary_key].duplicated().sum()
    missing_keys = cleaned[primary_key].isna().sum()

    print("\nPrimary Key:", primary_key)
    print("Duplicate keys:", duplicate_keys)
    print("Missing keys:", missing_keys)

    if duplicate_keys == 0 and missing_keys == 0:
        print("Primary key validation: PASSED")
    else:
        print("Primary key validation: FAILED")

    # Empty dataset validation
    if not cleaned.empty:
        print("Dataset loading validation: PASSED")
    else:
        print("Dataset loading validation: FAILED")

    # Dataset shape
    print("\nDataset shape:", cleaned.shape)

    print("\nValidation completed for:", filename)


# ==========================================
# 3. MAIN EXECUTION
# ==========================================

def main():

    print("\nSTARTING E-COMMERCE DATA VALIDATION")

    datasets = [
        (
            "orders_cleaned.csv",
            "olist_orders_dataset.csv",
            "order_id"
        ),
        (
            "customers_cleaned.csv",
            "olist_customers_dataset.csv",
            "customer_id"
        ),
        (
            "products_cleaned.csv",
            "olist_products_dataset.csv",
            "product_id"
        )
    ]

    for filename, raw_filename, primary_key in datasets:

        validate_dataset(
            filename,
            raw_filename,
            primary_key
        )

    print("\n" + "=" * 50)
    print("ALL DATASET VALIDATION CHECKS COMPLETED!")
    print("=" * 50)


# ==========================================
# 4. RUN VALIDATION
# ==========================================

if __name__ == "__main__":
    main()
