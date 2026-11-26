
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = [
    "Bread", "Milk", "Butter", "Eggs",
    "Coffee", "Sugar", "Biscuits",
    "Cheese", "Juice", "Chips",
    "Rice", "Flour", "Tea"
]

transactions = []

for i in range(1, 121):

    if i % 5 == 0:
        basket = ["Bread", "Milk", "Butter"]

    elif i % 5 == 1:
        basket = ["Bread", "Butter", "Eggs"]

    elif i % 5 == 2:
        basket = ["Milk", "Biscuits", "Coffee"]

    elif i % 5 == 3:
        basket = ["Rice", "Flour", "Sugar"]

    else:
        basket = random.sample(products, 3)

    if i % 3 == 0:
        basket.append(random.choice(products))

    if i == 118:
        basket = ["Tea"]

    if i == 119:
        basket = ["Cheese", "Juice"]

    if i == 120:
        basket = ["Bread", "Milk", "Bread"]

    date = datetime(2026, 1, 1) + timedelta(days=i)

    for product in basket:
        transactions.append({
            "transaction_id": i,
            "transaction_date": date.strftime("%Y-%m-%d"),
            "customer_id": 1000 + (i % 40),
            "product": product
        })

df = pd.DataFrame(transactions)

df.to_csv(
    "dataset/grocery_transactions.csv",
    index=False
)

print("Dataset generated successfully!")
print("Total transaction lines:", len(df))
print("Unique transactions:", df["transaction_id"].nunique())
print("Unique products:", df["product"].nunique())

print("\nFirst 10 rows:")
print(df.head(10))
