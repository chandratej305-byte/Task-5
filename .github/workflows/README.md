# Superstore Sales & Profitability Analytics

End-to-end data analytics project built by **Chandra tej** as part of the 30-day Data Analytics Internship at **Apexplanet**.

## Project Overview
This project analyzes 9,994 retail transactions to uncover revenue trends, statistical profitability drivers, customer behavior segments, and automated KPI reporting.

## Key Insights
- **Revenue & Order Value:** Total sales of **$2.30M** with a mean order value of **$229.86** (95% CI: $217.64 – $242.08).
- **Discount Impact:** Discounting is the strongest negative driver of profit (Linear Regression coefficient: `-210.93`).
- **Customer Segmentation (K-Means):** Identified 4 distinct buyer tiers—*VIP Champions* generate **$2,229.42** average profit per customer, while *Discount-Driven Loss Makers* (25.6% avg. discount) lose **-$95.01** per customer.
- **Segment & Shipping Behavior:** Consumer and Corporate profitability show no statistically significant difference ($p = 0.3923$), whereas Ship Mode preferences vary significantly across customer segments ($p = 0.0001$).

## Repository Structure
- `data/`: Cleaned and automated processed Superstore datasets.
- `notebooks/`: Statistical analysis, time-series decomposition, K-Means clustering, and regression modeling (`TASK_4_Analytics.ipynb`).
- `pipeline.py`: Automated ETL script that cleans data, calculates KPIs, and exports `Superstore_KPI_Report.xlsx`.
- `Superstore_Sales_Executive_Summary_Report.pdf`: 2-page executive report with dashboard visuals and business recommendations.

## How to Run the Automation Pipeline
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the pipeline:
   ```bash
   python pipeline.py
   ```
