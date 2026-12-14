
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="E-Commerce Intelligence & Analytics",
    page_icon="🛒",
    layout="wide"
)

BASE_PATH = Path(__file__).resolve().parent
DATA_FILE = BASE_PATH / "data" / "deployment" / "deployment_data.csv"

# Load deployment dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

st.title("🛒 E-Commerce Business Intelligence & Analytics")
st.caption(
    "Sales Performance | Customer Analytics | "
    "Product Intelligence | Payment Analysis"
)

try:
    data = load_data()
except FileNotFoundError:
    st.error("Deployment dataset not found. Check data/deployment/deployment_data.csv.")
    st.stop()

# Separate analysis sections
monthly = data[data["section"] == "monthly"].copy()
status = data[data["section"] == "status"].copy()
category = data[data["section"] == "category"].copy()
payment = data[data["section"] == "payment"].copy()
geography = data[data["section"] == "geography"].copy()

# Convert numeric columns
for df in [monthly, status, category, payment, geography]:
    for col in ["revenue", "orders", "items"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# Business overview
st.subheader("📊 Business Overview")

total_revenue = category["revenue"].sum()
total_orders = status.loc[
    status["order_status"] == "delivered", "orders"
].sum()
total_items = category["items"].sum()
average_order_value = total_revenue / total_orders if total_orders else 0
total_states = geography["customer_state"].nunique()

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Revenue", f"R$ {total_revenue:,.2f}")
c2.metric("Delivered Orders", f"{total_orders:,.0f}")
c3.metric("Average Order Value", f"R$ {average_order_value:,.2f}")
c4.metric("Items Sold", f"{total_items:,.0f}")
c5.metric("States Covered", f"{total_states}")

st.divider()

# Monthly revenue trend
st.subheader("📈 Monthly Revenue Trend")

if not monthly.empty:
    monthly_revenue = (
        monthly.groupby("month", as_index=False)["revenue"]
        .sum()
        .sort_values("month")
    )

    fig = px.line(
        monthly_revenue,
        x="month",
        y="revenue",
        markers=True,
        title="Monthly Revenue Trend",
        template="plotly_white"
    )
    st.plotly_chart(fig, width="stretch")
else:
    st.info("Monthly revenue data is unavailable.")

# Monthly order trend
st.subheader("📦 Monthly Order Trend")

if not monthly.empty:
    monthly_orders = (
        monthly.groupby("month", as_index=False)["orders"]
        .sum()
        .sort_values("month")
    )

    fig = px.bar(
        monthly_orders,
        x="month",
        y="orders",
        title="Monthly Order Trend",
        template="plotly_white"
    )
    st.plotly_chart(fig, width="stretch")

# Product categories
st.subheader("🏆 Top 10 Product Categories by Revenue")

if not category.empty:
    top_categories = category.nlargest(10, "revenue")

    fig = px.bar(
        top_categories.sort_values("revenue"),
        x="revenue",
        y="category",
        orientation="h",
        title="Top 10 Product Categories",
        template="plotly_white"
    )
    st.plotly_chart(fig, width="stretch")

# Payment analysis
st.subheader("💳 Revenue by Payment Type")

if not payment.empty:
    fig = px.pie(
        payment,
        names="payment_type",
        values="revenue",
        hole=0.4,
        title="Payment Distribution by Value"
    )
    st.plotly_chart(fig, width="stretch")

# Geographic analysis
st.subheader("🌎 Customer Geographic Analysis")

if not geography.empty:
    geo = geography.sort_values("revenue", ascending=False)

    fig = px.bar(
        geo,
        x="customer_state",
        y="revenue",
        title="Revenue by Customer State",
        template="plotly_white"
    )
    st.plotly_chart(fig, width="stretch")

# Order status
st.subheader("📋 Order Status Analysis")

if not status.empty:
    fig = px.bar(
        status,
        x="order_status",
        y="orders",
        title="Orders by Status",
        template="plotly_white"
    )
    st.plotly_chart(fig, width="stretch")

# Aggregated data preview
with st.expander("View Aggregated Dataset Sample"):
    st.dataframe(data.head(20), width="stretch")

st.divider()

st.caption(
    "E-Commerce Business Intelligence & Customer Analytics "
    "| Brazilian Olist Dataset | Portfolio Project"
)
