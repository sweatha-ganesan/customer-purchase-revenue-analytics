import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Customer & E-commerce Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Purchase & E-commerce Analytics")
st.caption("Interactive Business Performance Dashboard")

@st.cache_data
def load_data():
    from pathlib import Path

    file_path = (
        Path(__file__).resolve().parent.parent
        / "Customer_Purchase_Revenue_Analytics.xlsx"
    )

    customers = pd.read_excel(file_path, sheet_name="Customers")
    products = pd.read_excel(file_path, sheet_name="Products")
    transactions = pd.read_excel(file_path, sheet_name="Transactions")

    return customers, products, transactions

try:
    customers_df, products_df, transactions_df = load_data()

    st.success("Datasets loaded successfully!")

    st.write("### Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", len(customers_df))
    col2.metric("Total Products", len(products_df))
    col3.metric("Total Transactions", len(transactions_df))
        # Revenue KPIs
    total_revenue = transactions_df["TotalValue"].sum()
    average_transaction_value = (
        total_revenue / len(transactions_df)
    )

    st.write("### Revenue Performance")

    col4, col5 = st.columns(2)

    col4.metric(
        "Total Revenue",
        f"₹{total_revenue:,.2f}"
    )

    col5.metric(
        "Average Transaction Value",
        f"₹{average_transaction_value:,.2f}"
    )
        # Customer Segmentation
    customer_metrics = (
        transactions_df.groupby("CustomerID")
        .agg(
            TransactionCount=("TransactionID", "count")
        )
        .reset_index()
    )

    customer_segments = customers_df.merge(
        customer_metrics,
        on="CustomerID",
        how="left"
    )

    customer_segments["TransactionCount"] = (
        customer_segments["TransactionCount"].fillna(0)
    )

    customer_segments["CustomerType"] = np.select(
        [
            customer_segments["TransactionCount"] == 0,
            customer_segments["TransactionCount"] == 1
        ],
        ["Non-Purchasing", "One-Time"],
        default="Repeat"
    )

    segment_counts = customer_segments["CustomerType"].value_counts()

    st.write("### Customer Segmentation")

    col6, col7, col8 = st.columns(3)

    col6.metric("Repeat Customers", int(segment_counts.get("Repeat", 0)))
    col7.metric("One-Time Customers", int(segment_counts.get("One-Time", 0)))
    col8.metric("Non-Purchasing Customers", int(segment_counts.get("Non-Purchasing", 0)))
    
    purchasing_customers = (
        segment_counts.get("Repeat", 0)
        + segment_counts.get("One-Time", 0)
    )

    repeat_customer_rate = (
        segment_counts.get("Repeat", 0) / purchasing_customers
    ) * 100
    st.metric(
        "Repeat Customer Rate",
        f"{repeat_customer_rate:.2f}%"
    )
        # Product Performance
    st.write("### Product Performance")

    product_performance = (
        transactions_df
        .groupby("ProductID")
        .agg(TotalRevenue=("TotalValue", "sum"))
        .reset_index()
        .merge(
            products_df[["ProductID", "ProductName", "Category"]],
            on="ProductID",
            how="left"
        )
        .sort_values("TotalRevenue", ascending=False)
        .head(10)
        .sort_values("TotalRevenue", ascending=True)
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        product_performance["ProductName"],
        product_performance["TotalRevenue"],
        edgecolor="black"
    )

    ax.set_title("Top 10 Products by Revenue")
    ax.set_xlabel("Total Revenue")
    ax.set_ylabel("Product")

    plt.tight_layout()
    st.bar_chart(
    product_performance.set_index("ProductName")["TotalRevenue"]
)
    plt.close(fig)
        # Category Performance
    category_revenue = (
        transactions_df
        .merge(
            products_df[["ProductID", "Category"]],
            on="ProductID",
            how="left"
        )
        .groupby("Category")["TotalValue"]
        .sum()
        .sort_values(ascending=False)
    )

    st.write("### Revenue by Product Category")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(
        category_revenue.index,
        category_revenue.values,
        edgecolor="black"
    )

    ax.set_ylabel("Total Revenue")
    ax.set_xlabel("Product Category")
    ax.set_title("Revenue by Product Category")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
        # Monthly Revenue Trends
    monthly_revenue = (
        transactions_df
        .assign(
            Month=transactions_df["TransactionDate"].dt.to_period("M")
        )
        .groupby("Month")["TotalValue"]
        .sum()
        .reset_index()
    )

    monthly_revenue["Month"] = monthly_revenue["Month"].astype(str)

    st.write("### Monthly Revenue Trends")

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        monthly_revenue["Month"],
        monthly_revenue["TotalValue"],
        marker="o",
        linewidth=2
    )

    ax.set_title("Monthly Revenue Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)
        # Regional Performance
    regional_revenue = (
        transactions_df
        .merge(
            customers_df[["CustomerID", "Region"]],
            on="CustomerID",
            how="left"
        )
        .groupby("Region")["TotalValue"]
        .sum()
        .sort_values(ascending=False)
    )

    st.write("### Revenue by Region")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(
        regional_revenue.index,
        regional_revenue.values,
        edgecolor="black"
    )

    ax.set_title("Revenue Contribution by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Total Revenue")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
        # Data Quality Note
    st.write("### Data Quality Note")

    st.info(
        "201 transactions (20.1% of the dataset) have transaction "
        "dates earlier than the corresponding customer signup dates. "
        "These records are retained for overall revenue analysis, "
        "but excluded from chronology-dependent analysis."
    )

except Exception as e:
    st.error(f"Error loading datasets: {e}")
