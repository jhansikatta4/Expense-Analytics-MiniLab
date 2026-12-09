
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Step 1: Read the original dataset
df = pd.read_csv("expenses.csv")

print("Original Dataset:")
print(df)

# Step 2: Display original row count and missing values
original_rows = len(df)
missing_values = df["amount"].isna().sum()

print("\nOriginal number of rows:", original_rows)
print("Missing amounts:", missing_values)

# Step 3: Convert amount column into numeric format
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Step 4: Identify and remove duplicate transaction IDs
duplicate_count = df.duplicated(
    subset=["transaction_id"]
).sum()

df = df.drop_duplicates(
    subset=["transaction_id"],
    keep="first"
).copy()

print("\nDuplicate rows removed:", duplicate_count)

# Step 5: Fill missing amounts using category-wise median
for category in df["category"].unique():
    median_value = df.loc[
        df["category"] == category, "amount"
    ].median()

    mask = (
        (df["category"] == category) &
        (df["amount"].isna())
    )

    df.loc[mask, "amount"] = median_value

# Step 6: Check whether all amounts are valid
if df["amount"].isna().any():
    raise ValueError("Some amounts could not be imputed.")

# Step 7: Save cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCleaned Dataset:")
print(df)

print("\nClean row count:", len(df))

# Step 8: Calculate category-wise expense totals
category_totals = df.groupby(
    "category"
)["amount"].sum()

print("\nCategory-wise Expense Totals:")
print(category_totals)

# Step 9: Save category totals
category_totals.to_csv("category_totals.csv")

# Step 10: Create bar chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    category_totals.index,
    category_totals.values
)

plt.title("College Club Expenses by Category")
plt.xlabel("Expense Category")
plt.ylabel("Total Expense (₹)")

plt.bar_label(
    bars,
    labels=[f"₹{value:,.0f}" for value in category_totals.values],
    padding=3
)

plt.tight_layout()

# Step 11: Save chart
plt.savefig("category_totals.png")

plt.show()

# Step 12: Display final summary
print("\nTotal Expense: ₹", category_totals.sum())

print("\nExpense analysis completed successfully!")
