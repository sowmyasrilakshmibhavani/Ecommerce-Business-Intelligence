
# ==========================================
# E-COMMERCE VISUALIZATION MODULE
# ==========================================

import plotly.express as px


def monthly_revenue_chart(monthly_data):

    fig = px.line(
        monthly_data,
        x="month",
        y="revenue",
        title="Monthly Revenue Trend",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue",
        template="plotly_white"
    )

    return fig


def order_status_chart(orders):

    status_data = (
        orders["order_status"]
        .value_counts()
        .reset_index()
    )

    status_data.columns = ["order_status", "total_orders"]

    fig = px.pie(
        status_data,
        names="order_status",
        values="total_orders",
        title="Order Status Distribution",
        hole=0.4
    )

    return fig


def top_products_chart(product_data):

    fig = px.bar(
        product_data,
        x="product",
        y="revenue",
        title="Top 10 Products by Revenue",
        template="plotly_white"
    )

    return fig
