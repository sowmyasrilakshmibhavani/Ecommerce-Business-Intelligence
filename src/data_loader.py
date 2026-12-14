
# ==========================================
# E-COMMERCE DATA LOADER
# ==========================================

import pandas as pd
from pathlib import Path

# Project directory
BASE_PATH = Path(__file__).resolve().parent.parent

# Processed data directory
DATA_PATH = BASE_PATH / "data" / "processed"


def load_dataset(filename):

    file_path = DATA_PATH / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {file_path}"
        )

    return pd.read_csv(file_path)


def load_orders():
    return load_dataset("orders_cleaned.csv")


def load_customers():
    return load_dataset("customers_cleaned.csv")


def load_products():
    return load_dataset("products_cleaned.csv")


def load_order_items():
    return load_dataset("order_items_cleaned.csv")


def load_payments():
    return load_dataset("payments_cleaned.csv")


def load_category_translation():
    return load_dataset("category_translation_cleaned.csv")


def load_all_datasets():

    orders = load_orders()
    customers = load_customers()
    products = load_products()
    order_items = load_order_items()
    payments = load_payments()
    category_translation = load_category_translation()

    return (
        orders,
        customers,
        products,
        order_items,
        payments,
        category_translation
    )


# ==========================================
# TEST DATA LOADING
# ==========================================

if __name__ == "__main__":

    datasets = load_all_datasets()

    names = [
        "Orders",
        "Customers",
        "Products",
        "Order Items",
        "Payments",
        "Category Translation"
    ]

    print("\nALL DATASETS LOADED SUCCESSFULLY!")

    for name, df in zip(names, datasets):
        print(f"{name}: {df.shape}")
