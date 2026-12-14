# E-Commerce Business Intelligence & Customer Analytics

## Project Overview
An end-to-end Data Analytics project using the Brazilian Olist E-Commerce dataset. The project analyzes sales performance, customer behavior, product performance, payment methods, and geographical trends to generate meaningful business insights.

## Business Objectives
- Analyze overall sales and revenue performance.
- Understand customer distribution and purchasing patterns.
- Identify top-performing product categories.
- Analyze payment methods.
- Examine geographical sales distribution.
- Monitor monthly revenue and order trends.

## Tools & Technologies
- **Python:** Data cleaning, preprocessing, and analysis
- **Pandas & NumPy:** Data manipulation
- **Plotly:** Interactive visualizations
- **Streamlit:** Interactive web application
- **Power BI:** Business intelligence dashboards
- **Jupyter Notebook:** Data exploration
- **Git & GitHub:** Version control

## Dataset
Brazilian Olist E-Commerce Public Dataset.

The dataset contains information about orders, customers, products, payments, sellers, reviews, and geographical locations.

Dataset source: [Olist Brazilian E-Commerce Dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Project Structure
- `app.py` – Streamlit dashboard application
- `data/` – Raw and processed datasets
- `notebooks/` – Data exploration and quality assessment
- `src/` – Python source code for cleaning, loading, and validation
- `sql/` – SQL analysis
- `powerbi/` – Power BI dashboards
- `documentation/` – Project documentation
- `requirements.txt` – Python dependencies

## Interactive Dashboard
The Streamlit application provides:
- Business overview and KPI metrics
- Monthly revenue trend
- Monthly order trend
- Top product categories by revenue
- Revenue by payment type
- Customer geographic analysis
- Interactive order-status and purchase-date filters

## Power BI Dashboard
The Power BI dashboard provides business intelligence reports for sales, customers, geography, products, and delivery performance.

## How to Run the Application

1. Clone this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

## Project Status
Interactive Streamlit dashboard developed and running locally. Cloud deployment and final documentation are in progress.