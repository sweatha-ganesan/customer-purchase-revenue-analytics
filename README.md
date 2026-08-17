# Customer Purchase & Revenue Analytics
## Project Overview
An end-to-end e-commerce analytics project focused on understanding customer purchasing behavior, revenue performance, product and category performance, regional trends, and customer retention.
The project uses SQL, Excel, and Power BI to analyze the data and identify useful business insights.

## Business Objective
The analysis aims to answer questions such as:
- How many customers are purchasing and how frequently do they purchase?
- What proportion of customers are repeat customers?
- Which regions and categories generate the most revenue?
- Which products have the highest revenue and unit sales?
- How does revenue vary across regions and categories?
- How much revenue comes from repeat versus one-time customers?
- How long does it take customers to make their first purchase?
- How frequently do repeat customers purchase again?

## Tools Used
- **SQL (MySQL)** — data analysis, joins, aggregations, subqueries, date functions and window functions
- **Microsoft Excel** — KPI analysis, summary tables and supporting visualizations
- **Power BI** — interactive dashboard and data visualization
- **GitHub** — project documentation and version control

##  Analysis Areas

### Customer Analysis
- Total customers
- Purchasing customers
- Purchase rate
- Repeat customer rate
- Transactions per customer
- Revenue per customer
- Top customers by revenue

### Transaction Analysis
- Total transactions
- Total units sold
- Total revenue
- Average transaction value
- Monthly revenue trends

### Product & Category Analysis
- Revenue by category
- Units sold by category
- Revenue per unit
- Top products by revenue
- Top products by unit sales
- Top products by revenue per unit

### Regional Analysis
- Revenue by region
- Purchasing customers by region
- Revenue per purchasing customer
- Purchase rate by region
- Repeat customer rate by region
- Region × category revenue

### Funnel & Retention Analysis
- Registered → purchasing customer funnel
- First purchase analysis
- Signup → first purchase timing
- Average gap between purchases
- Repeat vs one-time revenue contribution

## Key Findings
- Total revenue was approximately **₹690K**.
- **99.50%** of registered customers made at least one purchase.
- Repeat customers contributed approximately **99.08% of total revenue**.
- **Books** generated the highest revenue among the four categories.
- **Electronics** had the highest revenue per unit among the categories.
- **South America** generated the highest regional revenue.
- The average gap between purchases was approximately **55.87 days**.
- The signup-to-first-purchase analysis identified date inconsistencies in the source data, which were considered when calculating the valid average timing.

## Business Recommendations

1. **Focus on customer retention**
   - Repeat customers contribute the majority of revenue, so retaining existing customers should remain a key priority.

2. **Support strong-performing categories**
   - Categories such as Books and Electronics can be evaluated for inventory, pricing and promotional opportunities.

3. **Explore regional opportunities**
   - South America shows the highest revenue among the analysed regions and can be evaluated for further growth.

4. **Use product-level performance**
   - High-revenue and high-revenue-per-unit products can support inventory and promotional decisions.

5. **Track customer lifecycle behaviour**
   - Monitoring first purchases and repeat purchasing patterns can help identify opportunities to improve customer retention.

## Project Files
| File | Description |
|---|---|
| `Customer_Purchase_Revenue_Analytics.sql` | SQL queries used for customer, transaction, product, category, regional and retention analysis |
| `Customer_Purchase_Revenue_Analytics.xlsx` | Excel analysis, KPI calculations and supporting charts |
| `Customer_Purchase_Revenue_Analytics.pbix` | Power BI dashboard |
| `Customer_Purchase_Revenue_Analytics_Documentation.pdf` | Detailed project documentation, methodology, findings and recommendations |

## Power BI Dashboard
The dashboard provides an interactive view of:
- Revenue by region
- Revenue by category
- Top 10 products by revenue
- Monthly revenue trend
- Customer purchasing KPIs
- Purchase and repeat-customer metrics

## Skills Demonstrated

**SQL:** Joins, aggregations, `GROUP BY`, `CASE`, subqueries, date functions and window functions such as `LAG()`.

**Excel:** KPI calculations, summary tables, analysis and visualization.

**Power BI:** Data modelling, DAX measures, KPI cards, slicers, charts and dashboard design.

**Business Analysis:** Business-question framing, KPI interpretation, data-quality checking, insight generation and recommendations.
