
# ==========================================
# E-COMMERCE DATA VALIDATION
# Project: E-Commerce Revenue Intelligence
# ==========================================

import pandas as pd
from pathlib import Path

# Project paths
BASE_PATH = Path(r"E:\project 1")

RAW_PATH = BASE_PATH / "data" / "raw" / "olist_dataset"

PROCESSED_PATH = BASE_PATH / "data" / "processed"


def validate_dataset(filename, raw_filename, primary_key):

    print("\n====================================")
    print(f"VALIDATING: {filename}")
    print("====================================")

    # Load original dataset
    original = pd.read_csv(RAW_PATH / raw_filename)

    # Load cleaned dataset
    cleaned = pd.read_csv(PROCESSED_PATH / filename)

    # Compare row counts
    print("\nOriginal rows:", len(original))
    print("Processed rows:", len(cleaned))

    if len(original) == len(cleaned):
        print("Row count validation: PASSED")
    else:
        print("Row count validation: FAILED")

    # Check primary key
    duplicate_keys = cleaned[primary_key].duplicated().sum()

    print("\nPrimary key:", primary_key)
    print("Duplicate primary keys:", duplicate_keys)

    if duplicate_keys == 0:
        print("Primary key validation: PASSED")
    else:
        print("Primary key validation: FAILED")

    # Check empty dataset
    if not cleaned.empty:
        print("Dataset loading validation: PASSED")
    else:
        print("Dataset loading validation: FAILED")

    print("\nDataset shape:", cleaned.shape)


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("Starting Dataset Validation...")

    validate_dataset(
        "orders_cleaned.csv",
        "olist_orders_dataset.csv",
        "order_id"
    )

    validate_dataset(
        "customers_cleaned.csv",
        "olist_customers_dataset.csv",
        "customer_id"
    )

    validate_dataset(
        "products_cleaned.csv",
        "olist_products_dataset.csv",
        "product_id"
    )

    print("\nAll Dataset Validation Checks Completed!")
