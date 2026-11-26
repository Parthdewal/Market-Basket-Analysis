
import os
import pandas as pd
import oracledb

# Read cleaned transaction data
df = pd.read_csv("dataset/cleaned_transactions.csv")

# Connect to Oracle using environment variables
connection = oracledb.connect(
    user=os.environ["ORACLE_USER"],
    password=os.environ["ORACLE_PASSWORD"],
    dsn="localhost:1521/FREEPDB1"
)

cursor = connection.cursor()

try:
    # Insert unique customers
    customers = df["customer_id"].drop_duplicates().tolist()

    cursor.executemany(
        "INSERT INTO CUSTOMERS (CUSTOMER_ID) VALUES (:1)",
        [(int(customer),) for customer in customers]
    )

    # Insert unique products
    products = df["product"].drop_duplicates().tolist()

    cursor.executemany(
        "INSERT INTO PRODUCTS (PRODUCT_NAME) VALUES (:1)",
        [(product,) for product in products]
    )

    # Insert unique transactions
    transactions = df[
        ["transaction_id", "transaction_date", "customer_id"]
    ].drop_duplicates("transaction_id")

    cursor.executemany(
        """
        INSERT INTO TRANSACTIONS
        (TRANSACTION_ID, TRANSACTION_DATE, CUSTOMER_ID)
        VALUES (:1, TO_DATE(:2, 'YYYY-MM-DD'), :3)
        """,
        [
            (int(row.transaction_id), row.transaction_date, int(row.customer_id))
            for row in transactions.itertuples(index=False)
        ]
    )

    # Get product IDs
    cursor.execute("SELECT PRODUCT_ID, PRODUCT_NAME FROM PRODUCTS")
    product_ids = {
        name: product_id
        for product_id, name in cursor.fetchall()
    }

    # Insert transaction details
    details = [
        (int(row.transaction_id), product_ids[row.product])
        for row in df.itertuples(index=False)
    ]

    cursor.executemany(
        """
        INSERT INTO TRANSACTION_DETAILS
        (TRANSACTION_ID, PRODUCT_ID)
        VALUES (:1, :2)
        """,
        details
    )

    connection.commit()

    print("Data loaded successfully!")
    print("Customers:", len(customers))
    print("Products:", len(products))
    print("Transactions:", len(transactions))
    print("Transaction details:", len(details))

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()
