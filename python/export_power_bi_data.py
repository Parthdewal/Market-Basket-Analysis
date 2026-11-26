
import os
import oracledb
import pandas as pd
from pathlib import Path

# Connect to Oracle Database using environment variables
connection = oracledb.connect(
    user=os.environ["ORACLE_USER"],
    password=os.environ["ORACLE_PASSWORD"],
    dsn="localhost:1521/FREEPDB1"
)

# Power BI output folder
output_folder = Path(__file__).parent.parent / "power_bi"
output_folder.mkdir(exist_ok=True)

# SQL queries for Power BI
queries = {
    "sales_data.csv": """
        SELECT
            T.TRANSACTION_ID,
            T.TRANSACTION_DATE,
            T.CUSTOMER_ID,
            P.PRODUCT_NAME
        FROM TRANSACTIONS T
        JOIN TRANSACTION_DETAILS TD
            ON T.TRANSACTION_ID = TD.TRANSACTION_ID
        JOIN PRODUCTS P
            ON TD.PRODUCT_ID = P.PRODUCT_ID
        ORDER BY T.TRANSACTION_ID
    """,

    "product_summary.csv": """
        SELECT
            P.PRODUCT_NAME,
            COUNT(DISTINCT TD.TRANSACTION_ID) AS TRANSACTION_COUNT
        FROM PRODUCTS P
        JOIN TRANSACTION_DETAILS TD
            ON P.PRODUCT_ID = TD.PRODUCT_ID
        GROUP BY P.PRODUCT_NAME
        ORDER BY TRANSACTION_COUNT DESC
    """,

    "daily_transactions.csv": """
        SELECT
            TRUNC(TRANSACTION_DATE) AS PURCHASE_DATE,
            COUNT(*) AS TOTAL_TRANSACTIONS
        FROM TRANSACTIONS
        GROUP BY TRUNC(TRANSACTION_DATE)
        ORDER BY PURCHASE_DATE
    """,

    "basket_size.csv": """
        SELECT
            TRANSACTION_ID,
            COUNT(*) AS ITEMS_IN_BASKET
        FROM TRANSACTION_DETAILS
        GROUP BY TRANSACTION_ID
        ORDER BY TRANSACTION_ID
    """
}

try:
    # Export query results as CSV files
    for filename, query in queries.items():
        df = pd.read_sql(query, connection)
        df.to_csv(output_folder / filename, index=False)
        print(f"Exported {filename}: {len(df)} rows")

finally:
    connection.close()

print("\nPower BI data export completed successfully!")
