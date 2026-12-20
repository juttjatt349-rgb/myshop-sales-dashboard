
import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="MyShop Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Dashboard title
st.title("🛒 MyShop Sales Dashboard")
st.subheader("Sales Performance Overview")

# Load data
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(
    BASE_DIR, "data", "clean", "orders_clean.csv"
)

if not os.path.exists(file_path):
    st.error("Clean orders CSV file not found. Run pipeline.py first.")
    st.stop()

data = pd.read_csv(file_path)

if data.empty:
    st.error("Your orders CSV file is empty. Run pipeline.py first.")
    st.stop()

# Calculate metrics
total_sales = data["total"].sum()
total_orders = data["order_id"].nunique()
total_customers = data["customer_id"].nunique()
average_order = total_sales / total_orders if total_orders else 0

# KPI cards
st.markdown("### Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"Rs. {total_sales:,.0f}")
col2.metric("Total Orders", f"{total_orders}")
col3.metric("Customers", f"{total_customers}")
col4.metric("Average Order", f"Rs. {average_order:,.0f}")

st.divider()

# Category sales
st.subheader("Category-wise Sales")

category_sales = data.groupby("category")["total"].sum()

st.bar_chart(category_sales)

# Monthly sales
st.subheader("Monthly Sales Trend")

data["order_date"] = pd.to_datetime(
    data["order_date"], errors="coerce"
)

monthly_sales = (
    data.dropna(subset=["order_date"])
    .assign(month=lambda x: x["order_date"].dt.to_period("M").astype(str))
    .groupby("month")["total"]
    .sum()
    .sort_index()
)

st.line_chart(monthly_sales)

# City sales
st.subheader("City-wise Sales")

city_sales = data.groupby("city")["total"].sum().sort_values(
    ascending=False
)

st.bar_chart(city_sales)

# Data table
st.subheader("Order Details")

st.dataframe(data, use_container_width=True)

st.success("MyShop dashboard loaded successfully!")
