
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

print("MARKET BASKET ANALYSIS")
print("-" * 40)

# Step 1: Load dataset
df = pd.read_csv("dataset/grocery_transactions.csv")

print("\nOriginal records:", len(df))

# Step 2: Remove duplicate products
df = df.drop_duplicates(
    subset=["transaction_id", "product"]
)

print("Cleaned records:", len(df))

# Step 3: Create transaction baskets
transactions = df.groupby(
    "transaction_id"
)["product"].apply(list).tolist()

# Step 4: Convert baskets into binary matrix
encoder = TransactionEncoder()

encoded_array = encoder.fit(
    transactions
).transform(transactions)

basket_df = pd.DataFrame(
    encoded_array,
    columns=encoder.columns_
)

print("\nBasket matrix created successfully!")

# Step 5: Find frequent itemsets
frequent_items = apriori(
    basket_df,
    min_support=0.03,
    use_colnames=True
)

print("Frequent itemsets:", len(frequent_items))

# Step 6: Generate association rules
rules = association_rules(
    frequent_items,
    metric="confidence",
    min_threshold=0.1
)

# Step 7: Keep individual product pairs
rules = rules[
    (rules["antecedents"].apply(len) == 1) &
    (rules["consequents"].apply(len) == 1)
].copy()

# Step 8: Extract product names
rules["Product 1"] = rules["antecedents"].apply(
    lambda x: list(x)[0]
)

rules["Product 2"] = rules["consequents"].apply(
    lambda x: list(x)[0]
)

# Step 9: Select required metrics
result = rules[
    ["Product 1", "Product 2",
     "support", "confidence", "lift"]
].copy()

# Step 10: Sort by lift
result = result.sort_values(
    by="lift",
    ascending=False
)

# Step 11: Export top 10 rules
top_10 = result.head(10)

top_10.to_csv(
    "dataset/top_10_item_pairs.csv",
    index=False
)

# Step 12: Export cleaned transactions
df.to_csv(
    "dataset/cleaned_transactions.csv",
    index=False
)

# Step 13: Export frequent itemsets
frequent_items["itemsets"] = frequent_items[
    "itemsets"
].apply(lambda x: ", ".join(sorted(x)))

frequent_items.to_csv(
    "dataset/frequent_itemsets.csv",
    index=False
)

# Step 14: Display results
print("\nTOP 10 PRODUCT ASSOCIATION RULES")
print("-" * 60)

print(top_10.to_string(index=False))

print("\nAnalysis completed successfully!")
print("All output files saved inside dataset folder.")
