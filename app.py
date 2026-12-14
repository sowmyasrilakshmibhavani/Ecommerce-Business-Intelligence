
# =========================================================
# E-COMMERCE BUSINESS INTELLIGENCE & CUSTOMER ANALYTICS
# Interactive Streamlit Dashboard
# =========================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="E-Commerce Intelligence & Analytics",
    page_icon="🛒",
    layout="wide"
)

BASE_PATH = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_PATH / "src"))

from data_loader import load_all_datasets

# =========================================================
# 2. LOAD DATA
# =========================================================

@st.cache_data
def get_data():
    return load_all_datasets()


try:
    (
        orders,
        customers,
        products,
        order_items,
        payments,
        category_translation
    ) = get_data()

except Exception as error:
    st.error(f"Dataset loading failed: {error}")
    st.stop()

# =========================================================
# 3. DATA PREPARATION
# =========================================================

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

orders["month"] = (
    orders["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

order_items["price"] = pd.to_numeric(
    order_items["price"], errors="coerce"
)

order_items["freight_value"] = pd.to_numeric(
    order_items["freight_value"], errors="coerce"
)

payments["payment_value"] = pd.to_numeric(
    payments["payment_value"], errors="coerce"
)

# Merge product categories with English translations
products = products.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

products["category"] = (
    products["product_category_name_english"]
    .fillna(products["product_category_name"])
    .fillna("Unknown")
)

# =========================================================
# 4. HEADER
# =========================================================

st.title("🛒 E-Commerce Business Intelligence & Analytics")

st.caption(
    "Sales Performance | Customer Analytics | "
    "Product Intelligence | Payment Analysis"
)

st.divider()

# =========================================================
# 5. SIDEBAR FILTERS
# =========================================================

st.sidebar.title("Dashboard Filters")

available_statuses = sorted(
    orders["order_status"].dropna().unique()
)

selected_statuses = st.sidebar.multiselect(
    "Order Status",
    available_statuses,
    default=available_statuses
)

min_date = orders["order_purchase_timestamp"].min().date()
max_date = orders["order_purchase_timestamp"].max().date()

selected_dates = st.sidebar.date_input(
    "Purchase Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_orders = orders[
        (orders["order_status"].isin(selected_statuses)) &
        (orders["order_purchase_timestamp"].dt.date >= start_date) &
        (orders["order_purchase_timestamp"].dt.date <= end_date)
    ].copy()

else:
    filtered_orders = orders[
        orders["order_status"].isin(selected_statuses)
    ].copy()

# =========================================================
# 6. REVENUE DATA PREPARATION
# =========================================================

# Join order items with selected orders
sales = order_items.merge(
    filtered_orders[
        ["order_id", "month", "order_purchase_timestamp"]
    ],
    on="order_id",
    how="inner"
)

# Item revenue = product price + freight charge
sales["item_revenue"] = (
    sales["price"].fillna(0) +
    sales["freight_value"].fillna(0)
)

# =========================================================
# 7. KPI CALCULATIONS
# =========================================================

total_revenue = sales["item_revenue"].sum()

total_orders = filtered_orders["order_id"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

total_customers = customers[
    "customer_unique_id"
].nunique()

total_products_sold = sales["order_item_id"].count()

# =========================================================
# 8. KPI DISPLAY
# =========================================================

st.subheader("📊 Business Overview")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Total Revenue",
    f"R$ {total_revenue:,.2f}"
)

c2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c3.metric(
    "Average Order Value",
    f"R$ {average_order_value:,.2f}"
)

c4.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c5.metric(
    "Units Sold",
    f"{total_products_sold:,}"
)

st.divider()

# =========================================================
# 9. MONTHLY REVENUE TREND
# =========================================================

st.subheader("📈 Monthly Revenue Trend")

monthly_revenue = (
    sales.groupby("month")["item_revenue"]
    .sum()
    .reset_index(name="Revenue")
    .sort_values("month")
)

fig_revenue = px.line(
    monthly_revenue,
    x="month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    template="plotly_white"
)

st.plotly_chart(
    fig_revenue,
    use_container_width=True
)

# =========================================================
# 10. MONTHLY ORDER TREND
# =========================================================

st.subheader("📦 Monthly Order Trend")

monthly_orders = (
    filtered_orders.groupby("month")["order_id"]
    .nunique()
    .reset_index(name="Total Orders")
    .sort_values("month")
)

fig_orders = px.bar(
    monthly_orders,
    x="month",
    y="Total Orders",
    title="Monthly Order Trend",
    template="plotly_white"
)

st.plotly_chart(
    fig_orders,
    use_container_width=True
)

# =========================================================
# 11. TOP 10 PRODUCT CATEGORIES
# =========================================================

st.subheader("🏆 Top 10 Product Categories by Revenue")

category_sales = sales.merge(
    products[["product_id", "category"]],
    on="product_id",
    how="left"
)

top_categories = (
    category_sales.groupby("category")["item_revenue"]
    .sum()
    .reset_index(name="Revenue")
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig_categories = px.bar(
    top_categories.sort_values("Revenue"),
    x="Revenue",
    y="category",
    orientation="h",
    title="Top 10 Categories by Revenue",
    template="plotly_white"
)

st.plotly_chart(
    fig_categories,
    use_container_width=True
)

# =========================================================
# 12. PAYMENT TYPE ANALYSIS
# =========================================================

st.subheader("💳 Revenue by Payment Type")

payment_sales = payments.merge(
    filtered_orders[["order_id"]],
    on="order_id",
    how="inner"
)

payment_summary = (
    payment_sales.groupby("payment_type")["payment_value"]
    .sum()
    .reset_index(name="Payment Amount")
)

fig_payment = px.pie(
    payment_summary,
    names="payment_type",
    values="Payment Amount",
    hole=0.4,
    title="Payment Distribution by Value"
)

st.plotly_chart(
    fig_payment,
    use_container_width=True
)

# =========================================================
# 13. CUSTOMER STATE ANALYSIS
# =========================================================

st.subheader("🌎 Customer Geographic Analysis")

state_customers = (
    customers.groupby("customer_state")["customer_unique_id"]
    .nunique()
    .reset_index(name="Customers")
    .sort_values("Customers", ascending=False)
    .head(10)
)

fig_state = px.bar(
    state_customers,
    x="customer_state",
    y="Customers",
    title="Top 10 States by Customer Count",
    template="plotly_white"
)

st.plotly_chart(
    fig_state,
    use_container_width=True
)

# =========================================================
# 14. DATA PREVIEW
# =========================================================

with st.expander("View Dataset Samples"):

    st.write("Orders")
    st.dataframe(filtered_orders.head(10))

    st.write("Order Items")
    st.dataframe(sales.head(10))

    st.write("Products")
    st.dataframe(products.head(10))

    st.write("Payments")
    st.dataframe(payment_sales.head(10))

# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.caption(
    "E-Commerce Business Intelligence & Customer Analytics "
    "| Brazilian Olist Dataset | Portfolio Project"
)
