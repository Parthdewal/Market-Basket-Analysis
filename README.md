# 🛒 Market Basket Analysis

### Discovering Customer Purchasing Patterns Using Python, Oracle SQL & Power BI

## 📌 Project Overview

Market Basket Analysis is a data analytics project that identifies relationships between products frequently purchased together by customers.

The project uses transactional grocery data to discover purchasing patterns, generate product association rules, and present meaningful business insights through an interactive Power BI dashboard.

The primary objective is to help retailers understand customer buying behaviour, improve product placement, create product bundles, and develop effective cross-selling strategies.

## 🎯 Project Objectives

- Generate and analyse grocery transaction datasets.
- Clean and preprocess transactional data.
- Identify frequently purchased product combinations.
- Apply the Apriori algorithm to discover association rules.
- Store and analyse transactional data using Oracle Database.
- Create an interactive Power BI dashboard.
- Extract actionable business insights from customer purchasing patterns.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| MLxtend | Apriori algorithm and association rules |
| Oracle Database 26ai Free | Database management |
| SQL | Data storage and business queries |
| Power BI | Interactive dashboard and visualization |
| Matplotlib & Seaborn | Data visualization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Market-Basket-Analysis/
│
├── dataset/
│   ├── grocery_transactions.csv
│   ├── cleaned_transactions.csv
│   ├── frequent_itemsets.csv
│   └── top_10_item_pairs.csv
│
├── oracle_sql/
│   ├── create_tables.sql
│   └── analysis_queries.sql
│
├── power_bi/
│   ├── sales_data.csv
│   ├── daily_transactions.csv
│   ├── basket_size.csv
│   ├── product_summary.csv
│   ├── top_10_item_pairs.csv
│   └── top_10_item_pairs.xlsx
│
├── python/
│   ├── generate_dataset.py
│   ├── market_basket_analysis.py
│   ├── load_data_to_oracle.py
│   └── export_power_bi_data.py
│
├── .gitignore
└── README.md
```

## 📊 Dataset Information

The project uses a simulated grocery transaction dataset.

| Parameter | Value |
|---|---:|
| Original transaction records | 396 |
| Records after cleaning | 383 |
| Duplicate records removed | 13 |
| Unique transactions | 120 |
| Unique customers | 40 |
| Unique products | 13 |

### Products Included

Milk, Bread, Butter, Eggs, Rice, Sugar, Coffee, Biscuits, Flour, Juice, Tea, Cheese and Chips.

## ⚙️ Project Workflow

### 1. Dataset Generation

A grocery transaction dataset is generated using Python. It contains customer IDs, transaction IDs, transaction dates and purchased products.

### 2. Data Cleaning

The dataset is processed using Pandas.

- Duplicate records are identified and removed.
- Transaction data is cleaned.
- The cleaned dataset is exported as a CSV file.

### 3. Market Basket Analysis

The Apriori algorithm is used to identify frequent itemsets and association rules.

The analysis focuses on three important metrics:

**Support:** Measures how frequently a product combination appears in all transactions.

**Confidence:** Measures the probability of purchasing one product when another product has already been purchased.

**Lift:** Measures how strongly two products are associated compared with their independent occurrence.

### 4. Oracle Database Integration

Oracle Database is used to store and manage the transactional data.

The project includes the following tables:

- CUSTOMERS
- PRODUCTS
- TRANSACTIONS
- TRANSACTION_DETAILS

SQL queries are used to analyse product performance, customer purchases, basket sizes and product combinations.

### 5. Power BI Dashboard

The processed data is exported from Oracle and Python into CSV and Excel files for Power BI.

The dashboard presents:

- Total Transactions
- Unique Products
- Unique Customers
- Product-wise Transaction Analysis
- Product Distribution
- Top 10 Product Association Rules
- Date-based Filtering

## 📈 Key Analysis Results

The analysis generated 38 frequent itemsets and identified the following strong product associations.

| Product Combination | Support | Confidence | Lift |
|---|---:|---:|---:|
| Flour → Rice | 0.2000 | 0.8889 | 3.3333 |
| Rice → Flour | 0.2000 | 0.7500 | 3.3333 |
| Sugar → Flour | 0.1917 | 0.7419 | 3.2975 |
| Flour → Sugar | 0.1917 | 0.8519 | 3.2975 |
| Biscuits → Coffee | 0.2167 | 0.8387 | 3.0499 |

### Business Insights

- Flour and Rice show a strong purchasing association.
- Biscuits and Coffee are frequently purchased together.
- Sugar and Flour also demonstrate a strong association.
- These combinations can help retailers plan product bundles and promotional offers.

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later
- Oracle Database 26ai Free
- Git
- Power BI account

### 1. Clone the Repository

```bash
git clone https://github.com/Parthdewal/Market-Basket-Analysis.git
```

```bash
cd Market-Basket-Analysis
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn mlxtend openpyxl oracledb
```

### 4. Generate the Dataset

```bash
python python/generate_dataset.py
```

### 5. Run Market Basket Analysis

```bash
python python/market_basket_analysis.py
```

### 6. Configure Oracle Database

First, execute:

```text
oracle_sql/create_tables.sql
```

Configure the following environment variables before running the database scripts:

```bash
export ORACLE_USER="MBA_USER"
export ORACLE_PASSWORD="your_oracle_password"
```

Update the database DSN in the Python scripts if your Oracle connection details differ.

### 7. Load Data into Oracle

```bash
python python/load_data_to_oracle.py
```

### 8. Export Data for Power BI

```bash
python python/export_power_bi_data.py
```

The generated CSV files will be available in the `power_bi/` directory.

## 🚀 Future Enhancements

- Analyse larger real-world retail datasets.
- Build customer segmentation models.
- Develop a product recommendation system.
- Explore additional association rule mining algorithms.
- Add more interactive dashboard pages.
- Automate data processing and dashboard refreshes.

## 👨‍💻 Author

**Parth Dewal**

B.Tech – Computer Science and Engineering

GitHub: [@Parthdewal](https://github.com/Parthdewal)

## 🔗 Project Repository

[Market Basket Analysis – GitHub](https://github.com/Parthdewal/Market-Basket-Analysis)

---

*This project was developed for learning and practical application of Data Analytics, Database Management, Association Rule Mining and Business Intelligence.*
