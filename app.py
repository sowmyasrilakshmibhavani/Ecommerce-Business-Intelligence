import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="E-Commerce Intelligence & Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_PATH = Path(__file__).resolve().parent
DATA_FILE = BASE_PATH / "deployment" / "deployment_data.csv"

# =========================================================
# DARK BLUE DASHBOARD THEME
# =========================================================
NAVY = "#06152E"
NAVY_2 = "#0A2042"
CARD = "#102B52"
CARD_2 = "#153963"
BLUE = "#168BFF"
CYAN = "#23C9E8"
TEAL = "#24D6B5"
TEXT = "#F4F8FF"
MUTED = "#A9BEDA"
GRID = "#1C3B62"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    .stApp {{
        background:
          radial-gradient(circle at 50% -15%, #153D70 0%, transparent 42%),
          linear-gradient(135deg, {NAVY} 0%, #071B38 55%, #061329 100%);
        color: {TEXT};
    }}
    [data-testid="stHeader"] {{
        background: rgba(6,21,46,0.92);
    }}
    [data-testid="stToolbar"] {{ right: 1rem; }}
    .block-container {{
        max-width: 1550px;
        padding-top: 1.1rem;
        padding-bottom: 2.5rem;
    }}
    h1, h2, h3, p, label, span {{
        color: inherit;
    }}
    .hero {{
        background: linear-gradient(110deg, #0B2144, #123A70 58%, #0B2347);
        border: 1px solid #24518A;
        border-radius: 15px;
        padding: 18px 22px;
        text-align: center;
        box-shadow: 0 8px 28px rgba(0,0,0,0.22), inset 0 1px 0 rgba(255,255,255,0.08);
        margin-bottom: 14px;
    }}
    .hero-title {{
        color: #54A9FF;
        font-size: 27px;
        font-weight: 800;
        letter-spacing: 0.2px;
        margin: 0;
        text-shadow: 0 0 18px rgba(22,139,255,0.22);
    }}
    .hero-subtitle {{
        color: #C0D8F5;
        font-size: 11px;
        margin-top: 5px;
        letter-spacing: 1.2px;
        text-transform: uppercase;
    }}
    .section-heading {{
        color: #EAF4FF;
        font-size: 15px;
        font-weight: 750;
        margin: 14px 0 9px 2px;
    }}
    .kpi-card {{
        background: linear-gradient(145deg, {CARD_2}, {CARD});
        border: 1px solid #285487;
        border-radius: 12px;
        padding: 15px 15px 13px 15px;
        min-height: 105px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.20), inset 0 1px 0 rgba(255,255,255,0.055);
    }}
    .kpi-label {{
        color: #B6CDE9;
        font-size: 11px;
        font-weight: 600;
        min-height: 18px;
    }}
    .kpi-value {{
        color: #FFFFFF;
        font-size: 25px;
        font-weight: 800;
        margin-top: 8px;
        letter-spacing: -0.6px;
        white-space: nowrap;
    }}
    .kpi-line {{
        height: 3px;
        width: 35px;
        border-radius: 5px;
        margin-top: 9px;
        background: linear-gradient(90deg, {BLUE}, {CYAN});
    }}
    div[data-testid="stPlotlyChart"] {{
        background: linear-gradient(145deg, #0D2548, #0A1D39);
        border: 1px solid #1D416D;
        border-radius: 12px;
        padding: 7px 7px 0 7px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.16);
    }}
    div[data-testid="stSelectbox"] label,
    div[data-testid="stMultiSelect"] label {{
        color: #C5D8EF !important;
        font-size: 11px;
        font-weight: 650;
    }}
    div[data-testid="stMultiSelect"] [data-baseweb="tag"] {{
        background: #14508C;
    }}
    div[data-testid="stSelectbox"] > div > div,
    div[data-testid="stMultiSelect"] > div > div {{
        background: #102B52;
        border-color: #285487;
        color: white;
    }}
    div[data-testid="stRadio"] label {{
        color: #D8E8FA !important;
    }}
    .stButton > button {{
        background: linear-gradient(90deg, #087BEA, #18A9E8);
        color: white;
        border: 1px solid #399CEB;
        border-radius: 8px;
        font-weight: 700;
    }}
    .stButton > button:hover {{
        color: white;
        border-color: #70C7FF;
        background: #126FC4;
    }}
    div[data-testid="stDataFrame"] {{
        border: 1px solid #244B78;
        border-radius: 10px;
    }}
    [data-testid="stExpander"] {{
        background: #0D2548;
        border: 1px solid #244B78;
        border-radius: 10px;
    }}
    .stAlert {{
        background: #102B52;
        color: #EAF4FF;
    }}
    hr {{
        border-color: #1D416D;
    }}
    footer {{ visibility: hidden; }}
    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# LOAD DATA
# =========================================================
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

try:
    data = load_data()
except FileNotFoundError:
    st.error(
        "Deployment dataset not found. Expected file: "
        "deployment/deployment_data.csv. Check the repository folder structure."
    )
    st.stop()
except Exception as error:
    st.error(f"Unable to load deployment dataset: {error}")
    st.stop()

required_columns = {
    "section", "revenue", "orders", "items",
    "month", "order_status", "category",
    "payment_type", "customer_state"
}
missing_columns = required_columns - set(data.columns)
if missing_columns:
    st.error(f"Deployment dataset is missing required columns: {', '.join(sorted(missing_columns))}")
    st.stop()

# =========================================================
# PREPARE SECTION DATA
# =========================================================
monthly = data[data["section"] == "monthly"].copy()
status = data[data["section"] == "status"].copy()
category = data[data["section"] == "category"].copy()
payment = data[data["section"] == "payment"].copy()
geography = data[data["section"] == "geography"].copy()

for section_df in [monthly, status, category, payment, geography]:
    for col in ["revenue", "orders", "items"]:
        if col in section_df.columns:
            section_df[col] = pd.to_numeric(
                section_df[col], errors="coerce"
            ).fillna(0)

# =========================================================
# HELPERS
# =========================================================
def money(value):
    return f"R$ {value:,.2f}"

def kpi_card(label, value):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-line"></div>
        </div>
        """,
        unsafe_allow_html=True
    )

def chart_layout(fig, height=300):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        margin=dict(l=18, r=18, t=48, b=25),
        title=dict(
            font=dict(size=13, color="#EAF4FF"),
            x=0.04,
            xanchor="left"
        ),
        font=dict(
            family="Inter, sans-serif",
            color="#D9E9FA",
            size=10
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=9, color="#D9E9FA")
        )
    )
    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor="#28496F",
        tickfont=dict(color="#B8CDE5")
    )
    fig.update_yaxes(
        gridcolor="#1B385B",
        zeroline=False,
        tickfont=dict(color="#B8CDE5")
    )
    return fig

def show_chart(fig, height=300):
    st.plotly_chart(
        chart_layout(fig, height),
        use_container_width=True,
        config={"displayModeBar": False}
    )

def apply_filter(frame, column, selection):
    if column in frame.columns and selection:
        return frame[frame[column].astype(str).isin(selection)]
    return frame

def get_selected_values(frame, column):
    if column not in frame.columns:
        return []
    return sorted(frame[column].dropna().astype(str).unique().tolist())

# =========================================================
# DASHBOARD HEADER
# =========================================================
st.markdown(
    """
    <div class="hero">
        <div class="hero-title">E-Commerce Intelligence & Analytics</div>
        <div class="hero-subtitle">Sales Performance&nbsp; • &nbsp;Customer Insights&nbsp; • &nbsp;Product Intelligence</div>
    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# FILTERS
# =========================================================
st.markdown('<div class="section-heading">Dashboard Filters</div>', unsafe_allow_html=True)

f1, f2, f3, f4 = st.columns(4)

month_values = get_selected_values(monthly, "month")
category_values = get_selected_values(category, "category")
state_values = get_selected_values(geography, "customer_state")
payment_values = get_selected_values(payment, "payment_type")

with f1:
    selected_months = st.multiselect(
        "Month",
        month_values,
        default=month_values,
        key="ecom_month_filter"
    )
with f2:
    selected_categories = st.multiselect(
        "Product Category",
        category_values,
        default=category_values,
        key="ecom_category_filter"
    )
with f3:
    selected_states = st.multiselect(
        "Customer State",
        state_values,
        default=state_values,
        key="ecom_state_filter"
    )
with f4:
    selected_payments = st.multiselect(
        "Payment Type",
        payment_values,
        default=payment_values,
        key="ecom_payment_filter"
    )

# Filter only the corresponding aggregate sections.
monthly_view = apply_filter(monthly, "month", selected_months)
category_view = apply_filter(category, "category", selected_categories)
geography_view = apply_filter(geography, "customer_state", selected_states)
payment_view = apply_filter(payment, "payment_type", selected_payments)

# If a filter is cleared, show an empty corresponding view rather than silently
# showing all values and implying the filter is active.
if not selected_months:
    monthly_view = monthly_view.iloc[0:0]
if not selected_categories:
    category_view = category_view.iloc[0:0]
if not selected_states:
    geography_view = geography_view.iloc[0:0]
if not selected_payments:
    payment_view = payment_view.iloc[0:0]

st.markdown(
    "<div style='color:#9FB8D5;font-size:10px;margin:2px 0 12px 2px;'>"
    "Filters apply to their matching analysis sections. KPI totals use the selected category and status data."
    "</div>",
    unsafe_allow_html=True
)

# =========================================================
# KPI CALCULATIONS
# =========================================================
total_revenue = category_view["revenue"].sum()
total_orders = status.loc[
    status["order_status"].astype(str).str.lower() == "delivered",
    "orders"
].sum()
total_items = category_view["items"].sum()
average_order_value = total_revenue / total_orders if total_orders else 0
total_states = geography_view["customer_state"].nunique()

st.markdown('<div class="section-heading">Business Performance Overview</div>', unsafe_allow_html=True)

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    kpi_card("TOTAL REVENUE", money(total_revenue))
with k2:
    kpi_card("DELIVERED ORDERS", f"{total_orders:,.0f}")
with k3:
    kpi_card("AVERAGE ORDER VALUE", money(average_order_value))
with k4:
    kpi_card("ITEMS SOLD", f"{total_items:,.0f}")
with k5:
    kpi_card("STATES COVERED", f"{total_states:,}")

# =========================================================
# CHART GRID - ROW 1
# =========================================================
st.markdown('<div class="section-heading">Sales & Product Performance</div>', unsafe_allow_html=True)

left, middle, right = st.columns([1.05, 1.0, 1.35], gap="medium")

with left:
    if not geography_view.empty:
        geo_top = geography_view.nlargest(8, "revenue").sort_values("revenue")
        fig = px.bar(
            geo_top,
            x="revenue",
            y="customer_state",
            orientation="h",
            title="Revenue by State",
            color_discrete_sequence=[BLUE]
        )
        fig.update_layout(showlegend=False)
        show_chart(fig, 285)
    else:
        st.info("No geographic data for the selected states.")

with middle:
    if not category_view.empty:
        fig = px.pie(
            category_view,
            names="category",
            values="items",
            hole=0.58,
            title="Items Sold by Category",
            color_discrete_sequence=[BLUE, CYAN, TEAL, "#6D83FF", "#A2B7FF", "#4DDBF0"]
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color=NAVY, width=2))
        )
        show_chart(fig, 285)
    else:
        st.info("No category data for the selected categories.")

with right:
    if not monthly_view.empty:
        monthly_revenue = (
            monthly_view.groupby("month", as_index=False)["revenue"]
            .sum()
            .sort_values("month")
        )
        fig = px.bar(
            monthly_revenue,
            x="month",
            y="revenue",
            title="Monthly Revenue Trend",
            color_discrete_sequence=[BLUE]
        )
        fig.update_traces(marker_line_width=0)
        show_chart(fig, 285)
    else:
        st.info("Monthly revenue data is unavailable for the selected months.")

# =========================================================
# CHART GRID - ROW 2
# =========================================================
st.markdown('<div class="section-heading">Customer, Payment & Category Insights</div>', unsafe_allow_html=True)

left, middle, right = st.columns([1.0, 1.0, 1.35], gap="medium")

with left:
    if not monthly_view.empty:
        monthly_orders = (
            monthly_view.groupby("month", as_index=False)["orders"]
            .sum()
            .sort_values("month")
        )
        fig = px.bar(
            monthly_orders,
            x="month",
            y="orders",
            title="Monthly Order Trend",
            color_discrete_sequence=[CYAN]
        )
        show_chart(fig, 285)
    else:
        st.info("Monthly order data is unavailable.")

with middle:
    if not payment_view.empty:
        fig = px.pie(
            payment_view,
            names="payment_type",
            values="revenue",
            hole=0.55,
            title="Revenue by Payment Type",
            color_discrete_sequence=[BLUE, CYAN, TEAL, "#657DFF", "#A4B8FF"]
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color=NAVY, width=2))
        )
        show_chart(fig, 285)
    else:
        st.info("Payment data is unavailable for the selected payment types.")

with right:
    if not category_view.empty:
        top_categories = category_view.nlargest(8, "revenue").sort_values("revenue")
        fig = px.bar(
            top_categories,
            x="revenue",
            y="category",
            orientation="h",
            title="Top Product Categories by Revenue",
            color_discrete_sequence=[TEAL]
        )
        fig.update_layout(showlegend=False)
        show_chart(fig, 285)
    else:
        st.info("Category revenue data is unavailable.")

# =========================================================
# CHART GRID - ROW 3
# =========================================================
st.markdown('<div class="section-heading">Geography & Order Operations</div>', unsafe_allow_html=True)

left, right = st.columns(2, gap="medium")

with left:
    if not geography_view.empty:
        geo_orders = geography_view.sort_values("orders", ascending=False).head(10)
        fig = px.bar(
            geo_orders,
            x="customer_state",
            y="orders",
            title="Top States by Order Volume",
            color_discrete_sequence=[BLUE]
        )
        show_chart(fig, 300)
    else:
        st.info("No order geography data available.")

with right:
    if not status.empty:
        status_chart = status.copy()
        fig = px.bar(
            status_chart,
            x="order_status",
            y="orders",
            title="Orders by Status",
            color_discrete_sequence=[CYAN]
        )
        show_chart(fig, 300)
    else:
        st.info("Order status data is unavailable.")

# =========================================================
# DATA PREVIEW
# =========================================================
with st.expander("View Aggregated Dataset Sample"):
    st.dataframe(data.head(20), use_container_width=True)

st.divider()
st.markdown(
    """
    <div style="text-align:center;color:#91AACA;font-size:10px;padding:8px 0;">
        E-Commerce Business Intelligence & Customer Analytics
        &nbsp; • &nbsp; Brazilian Olist Dataset
        &nbsp; • &nbsp; Built with Python, Pandas, Plotly & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
