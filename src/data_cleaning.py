
# ==================================================
# E-COMMERCE DATA CLEANING PIPELINE
# Project: E-Commerce Business Intelligence
# ==================================================

import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_PATH = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_PATH / "data" / "raw"
PROCESSED_PATH = BASE_PATH / "data" / "processed"

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

def load_dataset(filename):

    file_path = RAW_PATH / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    print(f"\nLoaded: {filename}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    return df


# --------------------------------------------------
# 3. DATA QUALITY FUNCTIONS
# --------------------------------------------------

def dataset_information(df, name):

    print(f"\nDataset Information: {name}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print(df.dtypes)


def check_missing_values(df, name):

    print(f"\nMissing Value Analysis: {name}")

    missing = df.isnull().sum()
    percentage = (missing / len(df) * 100).round(2)

    report = pd.DataFrame({
        "Missing Values": missing,
        "Missing Percentage": percentage
    })

    report = report[report["Missing Values"] > 0]

    if report.empty:
        print("No missing values found!")
    else:
        print(report)

    return report


def check_duplicates(df, name):

    duplicates = df.duplicated().sum()

    print(f"\nDuplicate Records in {name}: {duplicates}")

    return duplicates


# --------------------------------------------------
# 4. CLEAN ORDER DATA
# --------------------------------------------------

def clean_orders(df):

    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    print("\nOrder date conversion completed!")

    return df


# --------------------------------------------------
# 5. CLEAN PRODUCT DATA
# --------------------------------------------------

def clean_products(df):

    df = df.copy()

    df["product_category_name"] = (
        df["product_category_name"].fillna("unknown")
    )

    measurement_columns = [
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    for column in measurement_columns:
        df[column] = df[column].fillna(
            df[column].median()
        )

    print("\nProduct cleaning completed!")

    return df


# --------------------------------------------------
# 6. MAIN EXECUTION
# --------------------------------------------------

def main():

    print("\nSTARTING E-COMMERCE DATA CLEANING")
    print("=" * 55)

    # Load original datasets
    orders = load_dataset("olist_orders_dataset.csv")
    customers = load_dataset("olist_customers_dataset.csv")
    products = load_dataset("olist_products_dataset.csv")

    order_items = load_dataset(
        "olist_order_items_dataset.csv"
    )

    payments = load_dataset(
        "olist_order_payments_dataset.csv"
    )

    # Load category translation if available
    translation_file = (
        "product_category_name_translation.csv"
    )

    translation_path = RAW_PATH / translation_file

    if translation_path.exists():
        category_translation = load_dataset(
            translation_file
        )
    else:
        print(
            "\nWARNING: Category translation file not found."
        )
        category_translation = None

    # Clean orders and products
    orders = clean_orders(orders)
    products = clean_products(products)

    # Data quality checks
    datasets = [
        ("Orders", orders),
        ("Customers", customers),
        ("Products", products),
        ("Order Items", order_items),
        ("Payments", payments)
    ]

    if category_translation is not None:
        datasets.append(
            ("Category Translation", category_translation)
        )

    for name, df in datasets:

        dataset_information(df, name)
        check_missing_values(df, name)
        check_duplicates(df, name)

    # Export processed datasets
    cleaned_datasets = {
        "orders_cleaned.csv": orders,
        "customers_cleaned.csv": customers,
        "products_cleaned.csv": products,
        "order_items_cleaned.csv": order_items,
        "payments_cleaned.csv": payments
    }

    if category_translation is not None:
        cleaned_datasets[
            "category_translation_cleaned.csv"
        ] = category_translation

    for filename, df in cleaned_datasets.items():

        output_path = PROCESSED_PATH / filename

        df.to_csv(
            output_path,
            index=False
        )

        print(f"Exported: {filename}")

    print("\n" + "=" * 55)
    print("DATA CLEANING COMPLETED SUCCESSFULLY!")
    print("=" * 55)


# --------------------------------------------------
# 7. RUN PIPELINE
# --------------------------------------------------

if __name__ == "__main__":
    main()
