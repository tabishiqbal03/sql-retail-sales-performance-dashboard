# SQL Retail Sales Performance Dashboard

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)
![SQL](https://img.shields.io/badge/SQL-Reporting-green)
![License](https://img.shields.io/badge/License-Portfolio-lightgrey)

An end-to-end **SQL and Business Intelligence (BI) reporting project** that transforms raw retail sales data into management information reports and an interactive Power BI dashboard.

The project uses **Python and pandas** for data preparation, **SQLite and SQL** for the reporting layer, and **Power BI** for interactive visualisation and management decision support.

---

# Dashboard Preview

## Executive Overview

![Executive Overview](screenshots/executive_overview.png)

---

## Profitability & Operations

![Profitability & Operations](screenshots/profitability_operations.png)

---

## Customer Insights

![Customer Insights](screenshots/customer_insights.png)

---

# Project Overview

This project simulates a complete Management Information (MI) reporting workflow.

Rather than analysing data inside Power BI alone, the reporting pipeline follows a structured business process:

1. Clean and validate raw retail sales data using Python.
2. Load the cleaned dataset into a SQLite reporting database.
3. Execute reusable SQL reports that calculate KPIs and business metrics.
4. Automatically export reporting tables as CSV files.
5. Build an interactive Power BI dashboard for management reporting.

The completed dashboard provides:

- Executive KPI reporting
- Sales trend analysis
- Regional performance analysis
- Product performance analysis
- Customer analytics
- Discount profitability analysis
- Shipping performance monitoring

---

# Business Problem

Many organisations collect large volumes of transactional sales data but lack a repeatable process for turning that information into actionable business insights.

Decision-makers require clear answers to questions such as:

- How are sales changing over time?
- Which regions generate the highest profit?
- Which products are loss-making?
- Are discounts reducing profitability?
- Which customers generate the greatest value?
- Is shipping performance meeting expectations?

This project builds a repeatable reporting pipeline that answers these questions using SQL and presents the results through an executive dashboard.

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data cleaning and automation |
| pandas | Data transformation |
| SQLite | Reporting database |
| SQL | Business reporting queries |
| Power BI Desktop | Dashboard development |
| CSV | Reporting outputs |
| Git & GitHub | Version control |

---

# Project Architecture

```
                     Raw Retail Dataset
                              │
                              ▼
                  Python Data Cleaning
                 (clean_data.py)
                              │
                              ▼
                Cleaned CSV Dataset
                              │
                              ▼
              SQLite Reporting Database
             (management_reporting.db)
                              │
                              ▼
                 SQL Report Generation
                (8 Reporting Queries)
                              │
                              ▼
               Automated CSV Outputs
                (run_reports.py)
                              │
                              ▼
          Interactive Power BI Dashboard
                              │
                              ▼
              Management Business Insights
```

---

# Project Structure

```text
Retail-Sales-Performance-Dashboard/

│
├── dashboards/
│   ├── Retail Sales Performance Dashboard.pbix
│   └── dashboard_build_notes.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── management_reporting.db
│
├── outputs/
│   └── reports/
│
├── screenshots/
│   ├── executive_overview.png
│   ├── profitability_operations.png
│   └── customer_insights.png
│
├── sql/
│   ├── 01_data_quality_checks.sql
│   ├── 02_kpi_summary.sql
│   ├── 03_monthly_sales_trends.sql
│   ├── 04_region_performance.sql
│   ├── 05_category_performance.sql
│   ├── 06_customer_analysis.sql
│   ├── 07_shipping_performance.sql
│   └── 08_discount_profitability.sql
│
├── src/
│   ├── clean_data.py
│   ├── build_database.py
│   └── run_reports.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# SQL Reports

The reporting pipeline automatically generates eight analytical SQL reports, each focused on a different business area.

| Report | Purpose |
|---------|---------|
| **01_data_quality_checks.sql** | Validates row counts, duplicate records, missing values and data quality before reporting. |
| **02_kpi_summary.sql** | Produces executive KPIs including sales, profit, customers, orders, discounts and shipping metrics. |
| **03_monthly_sales_trends.sql** | Analyses monthly sales, profit, profit margin and year-on-year sales growth. |
| **04_region_performance.sql** | Compares sales and profitability across countries, regions and states. |
| **05_category_performance.sql** | Evaluates category and sub-category sales, profit margins and discount exposure. |
| **06_customer_analysis.sql** | Identifies high-value customers using sales, profit and order metrics. |
| **07_shipping_performance.sql** | Measures shipping performance across shipping methods and regions. |
| **08_discount_profitability.sql** | Assesses the relationship between discounting and profitability. |

Each report is executed automatically by `run_reports.py`, producing clean CSV files that can be consumed directly by Power BI.

---

# Dashboard Pages

## 1. Executive Overview

The Executive Overview page provides a high-level summary of business performance using key performance indicators and sales trends.

It includes:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Average Order Value
- Overall Profit Margin
- Monthly Sales Trend
- Top States by Sales
- Top Product Categories by Sales

This page is designed for senior management who require a quick overview of overall business performance.

---

## 2. Profitability & Operations

The Profitability & Operations dashboard focuses on operational performance and profitability.

Visuals include:

- Profitability by Discount Band
- Average Shipping Days by Shipping Mode
- Top States by Profit Margin
- Top Product Categories by Profit Margin

Conditional formatting is used throughout the dashboard to quickly identify profitable and underperforming areas.

---

## 3. Customer Insights

The Customer Insights dashboard analyses customer behaviour and customer value.

It includes:

- Top Customers by Sales
- Top Customers by Profit
- Customer Sales vs Profit Scatter Plot
- Customer Segment Comparison
- Interactive Cross Filtering
- Customer Tooltips

The scatter plot enables users to quickly identify high-value customers as well as customers generating high revenue but low profitability.

---

# Key Business Findings

## Executive KPIs

The completed reporting pipeline generated the following business metrics:

| KPI | Value |
|------|-------:|
| Total Sales | **$2,326,534** |
| Total Profit | **$292,297** |
| Total Orders | **5,111** |
| Total Customers | **804** |
| Total Units Sold | **38,654** |
| Average Order Value | **$455.20** |
| Overall Profit Margin | **12.56%** |
| Average Discount | **15.54%** |
| Average Shipping Time | **4 Days** |

---

## Regional Performance

Analysis identified several high-performing and underperforming regions.

### Strong performers

- California generated over **$457k** in sales and **$76k** in profit.
- New York produced more than **$310k** in sales with a profit margin exceeding **23%**.
- Washington consistently delivered strong profitability.

### Regions requiring attention

Several states generated substantial revenue while remaining unprofitable.

Examples include:

- Texas
- Pennsylvania
- Illinois
- Ohio
- Florida

These locations exhibited relatively high discount rates and negative profit margins.

---

## Product Performance

The analysis highlighted significant differences between product categories.

### Strong performers

- Copiers achieved the highest profit margin.
- Phones generated both high sales and strong profitability.
- Paper and Labels consistently produced excellent margins.

### Underperforming products

The following product groups generated significant revenue but poor profitability:

- Tables
- Bookcases
- Supplies
- Machines

These categories represent opportunities for pricing and discount optimisation.

---

## Discount Analysis

One of the strongest findings from the project was the relationship between discounts and profitability.

Key observations include:

- Orders with **no discount** generated a profit margin close to **30%**.
- Discounts up to **20%** generally remained profitable.
- Discounts above **20%** rapidly reduced profitability.
- The **50%+** discount band resulted in an overall negative profit margin.
- Every transaction in the highest discount band was loss-making.

This demonstrates how excessive discounting can significantly reduce business performance.

---

## Shipping Performance

Shipping analysis showed that:

- Same Day shipping consistently met delivery expectations.
- First Class averaged approximately **2 days**.
- Second Class averaged approximately **3 days**.
- Standard Class averaged approximately **5 days**, with around **30%** of deliveries exceeding the expected delivery window.

These findings suggest that Standard Class shipping should be reviewed to improve operational efficiency.

---

# Dataset

The project uses a retail sales dataset containing approximately **10,000 sales transactions** across multiple years.

The dataset includes:

- Customer information
- Product information
- Geographic locations
- Sales
- Profit
- Quantity
- Discount
- Shipping dates
- Customer segments
- Product categories

Additional reporting fields were engineered during the data preparation stage, including:

- Order Year
- Order Month
- Year-Month
- Shipping Days
- Profit Margin

The cleaned dataset is then loaded into SQLite before report generation.

---

# Running the Project

## 1. Clone the repository

```bash
git clone <repository-url>
cd Retail-Sales-Performance-Dashboard
```

## 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows

```bash
.venv\Scripts\activate
```

macOS/Linux

```bash
source .venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Prepare the data

Place the retail sales CSV inside

```text
data/raw/
```

## 5. Run the pipeline

```bash
python src/clean_data.py
python src/build_database.py
python src/run_reports.py
```

All SQL reports will automatically be generated inside

```text
outputs/reports/
```

## 6. Open Power BI

Open

```text
dashboards/Retail Sales Performance Dashboard.pbix
```
---

# Key Features

- End-to-end SQL and Business Intelligence workflow
- Automated Python data-cleaning pipeline
- Local SQLite reporting database
- Eight reusable SQL management reports
- Automated CSV report generation
- Data-quality validation before reporting
- Monthly and year-on-year performance analysis
- Regional, product and customer profitability reporting
- Discount impact analysis
- Shipping performance monitoring
- Three-page interactive Power BI dashboard
- Cross-filtering between visuals
- Interactive scatter plot tooltips
- Management-friendly KPI cards
- Relative file paths for portability
- Clear console output and error handling
- Re-runnable database and reporting pipeline

---

# Data Quality and Validation

Before any reporting is produced, the pipeline validates the source data to improve reliability.

The cleaning process:

- Standardises column names using snake case
- Parses and validates order and shipping dates
- Converts sales, quantity, discount and profit fields to numeric types
- Checks for invalid or missing values
- Confirms that shipping dates do not occur before order dates
- Removes completely empty rows
- Removes exact duplicate rows
- Removes duplicate row identifiers
- Retains valid loss-making transactions for profitability analysis
- Sorts and exports the cleaned dataset for database loading

The final cleaned dataset contains:

| Measure | Result |
|---|---:|
| Cleaned rows | 10,194 |
| Original columns | 21 |
| Missing required values | 0 |
| Exact duplicate rows | 0 |
| Duplicate row IDs | 0 |
| Loss-making line items retained | 1,901 |

Loss-making transactions were deliberately retained because they are essential for discount, product and regional profitability analysis.

---

# Database Design

The cleaned data is loaded into a SQLite database containing a single reporting table:

```text
sales_orders
```

The database file is created at:

```text
database/management_reporting.db
```

In addition to the cleaned source columns, the database-building process creates six derived reporting fields:

| Field | Description |
|---|---|
| `order_year` | Year extracted from the order date |
| `order_month` | Numeric order month |
| `order_month_name` | Written month name |
| `order_year_month` | Monthly reporting key in YYYY-MM format |
| `shipping_days` | Number of days between order and shipment |
| `profit_margin` | Profit divided by sales |

Indexes are created on frequently queried reporting fields, including:

- `order_date`
- `region`
- `category`
- `order_year_month`

This improves report execution and reflects a structured reporting-database approach.

---

# Reporting Outputs

Running the pipeline creates the following Power BI-ready report files:

```text
outputs/reports/data_quality_checks.csv
outputs/reports/kpi_summary.csv
outputs/reports/monthly_sales_trends.csv
outputs/reports/region_performance.csv
outputs/reports/category_performance.csv
outputs/reports/customer_analysis.csv
outputs/reports/shipping_performance.csv
outputs/reports/discount_profitability.csv
```

The files are exported using UTF-8 encoding with a byte-order mark to support reliable opening in Excel and import into Power BI.

---

# Management Reporting Rules

Several report classifications use project-specific business rules created for demonstration purposes.

Examples include:

- Profit margins below 5% are classified as low margin.
- Profit margins between 5% and 10% are classified as moderate margin.
- Customers with at least $10,000 in sales are classified as high value.
- Customers with at least $5,000 in sales are classified as medium value.
- Shipping durations above five days are classified as slow.
- Average discounts of 30% or more are flagged as high discount exposure.

These thresholds are illustrative rather than universal. In a real organisation, they would normally be agreed with business stakeholders.

---

# Skills Demonstrated

## SQL

- Aggregations
- Grouping and filtering
- Common table expressions
- Window functions
- Conditional logic
- Year-on-year calculations
- Safe division with `NULLIF`
- Management classifications
- Customer-level consolidation
- Regional and product profitability analysis

## Python and pandas

- File handling
- Data cleaning
- Type conversion
- Date parsing
- Data validation
- Duplicate handling
- Feature engineering
- Error handling
- Database loading
- Automated report execution

## Power BI

- KPI cards
- Line charts
- Bar and column charts
- Scatter plots
- Conditional formatting
- Interactive legends
- Cross-filtering
- Tooltips
- Page design
- Dashboard storytelling

## Business Analysis

- KPI development
- Management Information reporting
- Profitability analysis
- Customer value analysis
- Operational performance analysis
- Regional performance analysis
- Product performance analysis
- Data storytelling
- Decision-support reporting

---

# Limitations

- The project uses a static historical dataset rather than a live operational data source.
- SQLite was selected for portability and simplicity rather than enterprise-scale deployment.
- Power BI uses exported CSV reporting tables rather than a live database connection.
- Automated scheduling and refreshes are not included.
- The management thresholds are illustrative rather than organisation-specific.
- The source data contains sample or anonymised customer information.
- The project does not include forecasting or predictive modelling.

---

# Future Improvements

Potential enhancements include:

- Connect Power BI directly to a production SQL database
- Add scheduled pipeline execution
- Add automated Power BI refreshes
- Add SQL and Python unit tests
- Add RFM customer segmentation
- Add sales forecasting
- Add drill-through customer pages
- Add row-level security for regional users
- Migrate the reporting database to PostgreSQL or SQL Server
- Publish the report through Power BI Service where licensing permits
- Add a short dashboard demonstration video or GIF

---

# Repository Purpose

This project was created as a portfolio demonstration of an end-to-end SQL and Business Intelligence reporting workflow.

It is designed to demonstrate practical capability in:

- transforming raw data,
- building a reporting database,
- writing reusable SQL reports,
- automating report generation,
- and presenting business insights through Power BI.

The project is particularly relevant to roles such as:

- Data Analyst
- Business Intelligence Analyst
- Management Information Analyst
- Reporting Analyst
- Junior Analytics Engineer
- Graduate Data Analyst

---

# Licence

This project is intended for educational and personal portfolio use.

The retail dataset remains subject to the licence and terms of its original publisher. Review the original dataset licence before redistributing the raw data.