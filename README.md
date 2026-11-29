# Customer Purchase & Revenue Analytics

## Project Overview

An end-to-end e-commerce analytics project focused on understanding customer purchasing behaviour, revenue performance, product and category performance, regional trends, and customer retention.

The project uses SQL, Excel, Power BI and Python to analyse business data, identify meaningful patterns and communicate insights through dashboards.

## Business Objective

The objective is to understand customer purchasing behaviour and evaluate overall business performance by answering questions such as:

- How many customers are purchasing, and how frequently do they purchase?
- What proportion of purchasing customers are repeat customers?
- Which regions and categories generate the most revenue?
- Which products generate the highest revenue and unit sales?
- How does revenue vary across regions and categories?
- How much revenue comes from repeat versus one-time customers?
- How long does it take customers to make their first purchase?
- How frequently do repeat customers purchase again?
### 🚀 Live Dashboard

Explore the deployed interactive dashboard:

[**Open Customer Purchase & Revenue Analytics Dashboard**](https://customer-purchase-revenue-analytics-eefukwxwrgk5q83vc8t3jz.streamlit.app/)

## Dataset Description

The project uses three datasets:

| Dataset      | Records | Description                                   |
| ------------ | ------: | --------------------------------------------- |
| Customers    |     200 | Customer details, region and signup date      |
| Products     |     100 | Product details, category and price           |
| Transactions |   1,000 | Purchase transactions, quantities and revenue |

## Tools & Technologies

- **SQL (MySQL)** – Joins, aggregations, subqueries, date functions and window functions.
- **Microsoft Excel** – KPI analysis, summary tables and supporting visualisations.
- **Power BI** – Data modelling, DAX measures and interactive dashboards.
- **Python** – Exploratory data analysis and data validation.
- **Pandas** – Data manipulation, aggregation and analysis.
- **NumPy** – Numerical operations and data validation.
- **Matplotlib** – Data visualisation.
- **Streamlit** – Python-based business analytics dashboard.
- **GitHub** – Project documentation and version control.

## Analysis Areas

### 1. Customer Analysis

- Total customers and purchasing customers
- Purchase rate and repeat customer rate
- Transactions per customer
- Revenue per customer
- Customer segmentation
- Top customers by revenue

### 2. Transaction Analysis

- Total transactions and units sold
- Total revenue
- Average transaction value
- Monthly revenue trends

### 3. Product & Category Analysis

- Revenue by category
- Units sold by category
- Revenue per unit
- Top products by revenue
- Top products by unit sales
- Product-level performance comparison

### 4. Regional Analysis

- Revenue by region
- Purchasing customers by region
- Revenue per purchasing customer
- Purchase rate by region
- Repeat customer rate by region
- Region and category revenue comparison

### 5. Funnel & Retention Analysis

- Registered-to-purchasing customer funnel
- First purchase analysis
- Signup-to-first-purchase timing
- Average gap between purchases
- Repeat versus one-time customer revenue contribution

## Key Findings

- Total revenue was **₹689,995.56 (approximately ₹690K)**.
- **99.50%** of registered customers made at least one purchase.
- **187 out of 199 purchasing customers were repeat customers**, resulting in a repeat customer rate of **93.97%**.
- Repeat customers contributed **99.08% of total revenue**.
- **Books** generated the highest category revenue, contributing **27.85%** of total revenue.
- **Electronics** had the highest revenue per unit among the four categories.
- **TechPro Headphones** was the highest revenue-generating product, generating approximately **₹19,514**.
- **South America** generated the highest regional revenue, contributing **31.79%** of total revenue.
- The average gap between purchases was approximately **55.87 days**.

## Data Quality Assessment

During the Python analysis, I identified **201 transactions (20.1% of the dataset)** with transaction dates earlier than the corresponding customer signup dates.

Instead of deleting these records, I flagged the date inconsistencies and retained all 1,000 transactions for overall revenue and product analysis.

For analyses requiring valid signup-to-purchase chronology, I used a separate dataset containing **799 chronologically valid transactions**.

## Business Recommendations

1. **Focus on customer retention**

   - Repeat customers contribute the majority of revenue, making customer retention an important business priority.

2. **Support strong-performing categories**

   - Categories such as Books and Electronics can be evaluated for inventory and promotional opportunities.

3. **Explore regional opportunities**

   - South America shows the highest revenue among the analysed regions and can be evaluated for further growth.

4. **Use product-level performance**

   - High-revenue and high-volume products can support inventory and promotional planning.

5. **Track customer lifecycle behaviour**

   - Monitoring first purchases and repeat purchasing patterns can help identify opportunities to improve customer retention.

## Dashboards

### Power BI Dashboard

The Power BI dashboard provides an interactive view of:

- Revenue by region
- Revenue by category
- Top 10 products by revenue
- Monthly revenue trends
- Customer purchasing KPIs
- Purchase and repeat-customer metrics

### Python & Streamlit Dashboard

The Python extension includes exploratory data analysis in Jupyter Notebook and a Streamlit application presenting:

- Key performance indicators
- Customer segmentation
- Product performance
- Revenue by category
- Monthly revenue trends
- Regional performance

## Project Structure

```text
Customer-Purchase-Revenue-Analytics/
│
├── Customer_Purchase_Revenue_Analytics.sql
├── Customer_Purchase_Revenue_Analytics.xlsx
├── Customer_Purchase_Revenue_Analytics.pbix
├── Customer_Purchase_Revenue_Analytics_Documentation.pdf
├── README.md
│
└── Python_Extension/
    ├── data/
    │   └── Customer_Purchase_Revenue_Analytics.xlsx
    ├── notebooks/
    │   └── Customer_Analytics_EDA.ipynb
    ├── app/
    │   └── app.py
    └── requirements.txt
```

## Running the Streamlit Application

1. Clone or download the repository.
2. Navigate to the `Python_Extension` directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Navigate to the app directory:

```bash
cd app
```

5. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

## Skills Demonstrated

- **Data Analysis:** Data inspection, cleaning, validation, aggregation and exploratory analysis.
- **SQL:** Joins, GROUP BY, CASE, subqueries, date functions and window functions such as LAG().
- **Excel:** KPI calculations, summary tables and visualisation.
- **Power BI:** Data modelling, DAX measures, KPI cards, charts and dashboard design.
- **Python:** Pandas, NumPy and Matplotlib.
- **Streamlit:** Business analytics dashboard development.
- **Business Analysis:** Business-question framing, KPI interpretation, identifying data-quality issues, insight generation and business recommendations.

