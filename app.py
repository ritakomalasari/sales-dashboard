import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Sales Dashboard", layout="wide")

# Title
st.title("📊 Simple Sales Dashboard")

# Load data
df = pd.read_csv("sales_data.csv")

# Show raw data
st.subheader("Raw Data")
st.write(df)

# Filter by region
st.subheader("Filter by Region")
region = st.selectbox("Select Region", df["Region"].unique())
filtered_df = df[df["Region"] == region]

# Show filtered data
st.subheader("Filtered Data")
st.write(filtered_df)

# Metrics
st.subheader("Total Sales")
st.metric("Total Sales", int(filtered_df["Sales"].sum()))

# Charts
st.subheader("Sales Trend")
st.line_chart(filtered_df["Sales"])

st.subheader("Sales by Product")
product_sales = filtered_df.groupby("Product")["Sales"].sum()
st.bar_chart(product_sales)