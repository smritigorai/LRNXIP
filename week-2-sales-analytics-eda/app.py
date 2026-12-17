
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    layout="wide"
)

# Dashboard Title
st.title("E-Commerce Sales Performance Dashboard")
st.markdown("### Sales Analysis and Customer Insights")

# Load Dataset
df = pd.read_csv("ecommerce_sales_cleaned.csv")
df['order_date'] = pd.to_datetime(df['order_date'])

# Calculate KPIs
total_revenue = df['revenue'].sum()
total_orders = df['order_id'].nunique()
total_customers = df['customer_id'].nunique()
average_order_value = df.groupby('order_id')['revenue'].sum().mean()

# Display Metrics
col1, col2, col3, col4 = st.columns(
    [1, 1, 1, 1],
    gap="small"
)

with col1:
    st.metric("Total Revenue", f"₹{total_revenue:,.2f}")

with col2:
    st.metric("Total Orders", f"{total_orders:,}")

with col3:
    st.metric("Total Customers", f"{total_customers:,}")

with col4:
    st.metric("Average Order Value", f"₹{average_order_value:,.2f}")

st.divider()

# Monthly Revenue Chart
st.subheader("Monthly Sales Revenue")

df['month'] = df['order_date'].dt.to_period('M').astype(str)

monthly = df.groupby('month', as_index=False)['revenue'].sum()

fig1 = px.line(
    monthly,
    x='month',
    y='revenue',
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# Category-wise Sales
st.subheader("Category-wise Sales Revenue")

category = df.groupby('category', as_index=False)['revenue'].sum()

fig2 = px.bar(
    category,
    x='category',
    y='revenue',
    title="Revenue by Product Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Payment Method Analysis
st.subheader("Payment Method Distribution")

payment = df.groupby('payment_method', as_index=False)['order_id'].nunique()

fig3 = px.pie(
    payment,
    names='payment_method',
    values='order_id',
    title="Orders by Payment Method"
)

st.plotly_chart(fig3, use_container_width=True)

# Customer Segmentation
st.subheader("Customer Segmentation")

customer_data = df.groupby('customer_id').agg(
    order_frequency=('order_id', 'nunique'),
    total_spend=('revenue', 'sum')
).reset_index()

customer_data['tier'] = pd.qcut(
    customer_data['total_spend'].rank(method='first'),
    q=3,
    labels=['Bronze', 'Silver', 'Gold']
)

st.dataframe(customer_data, use_container_width=True)

st.success("Dashboard loaded successfully!")
