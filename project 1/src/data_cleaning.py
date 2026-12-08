
# ==========================================
# E-COMMERCE DATA CLEANING PIPELINE
# Project: E-Commerce Revenue Intelligence
# ==========================================

import pandas as pd
from pathlib import Path


# Define project directory
BASE_PATH = Path(r"E:\project 1")

# Define raw and processed folders
RAW_PATH = BASE_PATH / "data" / "raw" / "olist_dataset"
PROCESSED_PATH = BASE_PATH / "data" / "processed"

# Create processed folder if it does not exist
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


# Function to load a CSV dataset
def load_dataset(filename):

    file_path = RAW_PATH / filename

    df = pd.read_csv(file_path)

    print(f"\nDataset loaded: {filename}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    return df


# Main execution




# ==========================================
# DATA QUALITY ASSESSMENT FUNCTIONS
# ==========================================

def check_missing_values(df, dataset_name):

    print(f"\nMissing Value Analysis: {dataset_name}")

    missing = df.isnull().sum()

    missing_percentage = (
        missing / len(df) * 100
    ).round(2)

    missing_report = pd.DataFrame({
        "Missing Values": missing,
        "Missing Percentage": missing_percentage
    })

    missing_report = missing_report[
        missing_report["Missing Values"] > 0
    ]

    if missing_report.empty:
        print("No missing values found!")
    else:
        print(missing_report)

    return missing_report


def check_duplicates(df, dataset_name):

    duplicate_count = df.duplicated().sum()

    print(f"\nDuplicate Analysis: {dataset_name}")
    print("Total Duplicate Records:", duplicate_count)

    return duplicate_count



def dataset_information(df, dataset_name):

    print(f"\nDataset Information: {dataset_name}")

    print("Number of Rows:", df.shape[0])
    print("Number of Columns:", df.shape[1])

    print("\nColumn Data Types:")
    print(df.dtypes)
# ==========================================
# DATETIME TRANSFORMATION
# ==========================================

def convert_order_dates(df):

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

    print("\nOrder timestamp conversion completed!")

    return df

# ==========================================
# PRODUCT DATA CLEANING
# ==========================================

def clean_product_data(df):

    df = df.copy()

    # Replace missing product categories
    df["product_category_name"] = (
        df["product_category_name"].fillna("unknown")
    )

    # Fill missing physical measurements using median
    measurement_columns = [
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    for column in measurement_columns:
        df[column] = df[column].fillna(df[column].median())

    print("\nProduct data cleaning completed!")

    print("\nRemaining missing values:")
    print(df.isnull().sum())

    return df

# ==========================================
# MAIN EXECUTION
# ==========================================


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("Starting E-Commerce Data Pipeline...")

    # Load orders dataset
    orders = load_dataset("olist_orders_dataset.csv")

    # Convert order dates
    orders = convert_order_dates(orders)
    print("\nUpdated Order Data Types:")
    print(orders.dtypes)


    # ==========================================
# MISSING VALUES BY ORDER STATUS
# ==========================================

print("\nMissing Values by Order Status:")

missing_by_status = orders.groupby("order_status").agg(
    total_orders=("order_id", "count"),
    missing_approval=("order_approved_at", lambda x: x.isna().sum()),
    missing_carrier_date=("order_delivered_carrier_date", lambda x: x.isna().sum()),
    missing_delivery_date=("order_delivered_customer_date", lambda x: x.isna().sum())
)

print(missing_by_status)

# ==========================================
# INVESTIGATE MISSING DELIVERY DATES
# ==========================================

print("\nDelivered Orders with Missing Delivery Dates:")

missing_delivery_orders = orders[
    (orders["order_status"] == "delivered") &
    (orders["order_delivered_customer_date"].isna())
]

print("Total records:", len(missing_delivery_orders))

print(
    missing_delivery_orders[
        [
            "order_id",
            "customer_id",
            "order_purchase_timestamp",
            "order_delivered_carrier_date",
            "order_estimated_delivery_date"
        ]
    ]
)


print("\nUpdated Order Data Types:")
print(orders.dtypes)
customers = load_dataset("olist_customers_dataset.csv")
products = load_dataset("olist_products_dataset.csv")
products = clean_product_data(products)
# ==========================================
# PRODUCT MISSING VALUE ANALYSIS
# ==========================================

print("\nProduct Missing Value Analysis:")

product_missing = products[
    products.isnull().any(axis=1)
]

print("Products with missing values:", len(product_missing))

print("\nMissing values by product category:")

print(
    product_missing[
        ["product_id", "product_category_name",
         "product_weight_g", "product_length_cm",
         "product_height_cm", "product_width_cm"]
    ].head(10)
)

    # Orders quality checks
dataset_information(orders, "Orders")
check_missing_values(orders, "Orders")
check_duplicates(orders, "Orders")

    # Customers quality checks
dataset_information(customers, "Customers")
check_missing_values(customers, "Customers")
check_duplicates(customers, "Customers")

    # Products quality checks
dataset_information(products, "Products")
check_missing_values(products, "Products")
check_duplicates(products, "Products")

# ==========================================
# EXPORT CLEANED DATASETS
# ==========================================

orders.to_csv(
    PROCESSED_PATH / "orders_cleaned.csv",
    index=False
)

customers.to_csv(
    PROCESSED_PATH / "customers_cleaned.csv",
    index=False
)

products.to_csv(
    PROCESSED_PATH / "products_cleaned.csv",
    index=False
)

print("\nCleaned datasets exported successfully!")

print("\nExported files:")
print("1. orders_cleaned.csv")
print("2. customers_cleaned.csv")
print("3. products_cleaned.csv")


print("\nData Quality Assessment Completed!")
