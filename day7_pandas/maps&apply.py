import pandas as pd
import numpy as np

df = pd.DataFrame(
    {
        "order_id": ["ORD-101", "ORD-102", "ORD-103", "ORD-104", "ORD-105"],
        "customer": ["Akash", "Rahul", "Priya", "John", "Sneha"],
        "order_status": ["paid", "pending", "paid", "cancelled", "paid"],
        "order_total": [1200, 800, 2500, 500, 1500],
    }
)

print(df)

# What does map do?
# .map() works on a single Series (column). It replaces each value using a dictionary or function.

df["is_paid"] = df["order_status"].map(
    {"paid": True, "pending": False, "cancelled": False}
)


# Example 2: Using a function
df["status_upper"] = df["order_status"].map(lambda x: x.upper())
print(df[["order_status", "status_upper"]])

# When should you use map?
# - When replacing values using a dictionary.
# - When converting categories into numbers.
# - When applying a simple transformation to one column.

# 3. Method 2: .apply()
# What does apply do?

# .apply() executes a function on a Series or DataFrame.
# Example 1: Apply on a column
print("apply()")


def check_status(status):
    if status == "paid":
        return True
    else:
        return False


df["is_paid"] = df["order_status"].apply(check_status)
print(df[["order_status", "is_paid"]])

# Example 2: Apply row by row (axis=1) Suppose you want a new column called order_category.
# Business requirement:
# - Total greater than or equal to 1500 → High Value
# - Total below 1500 → Regular


def categorize_order(row):
    if row["order_total"] >= 1500:
        return "High Value"
    else:
        return "Low Value"


df["order_category"] = df.apply(categorize_order, axis=1)
print(df[["order_id", "order_total", "order_category"]])

# axis=0
# Column by column ->Applies the function down each column.
# axis=1
# Row by row ->Passes each complete row as a Series to your function.

# Method 3: Vectorized Operations
# What does vectorized mean?

# Instead of asking Python to process each row individually, you give Pandas one operation for the entire column.
# Example 1: Comparison
df["is_paid"] = df["order_status"] == "paid"

print(df[["order_status", "is_paid"]])
# Example 2: Arithmetic between columns
df["final_amount"] = df["order_total"] * 1.18

print(df[["order_total", "final_amount"]])
# 5. Compare all three methods
# Feature	map	apply	Vectorized
# Works on	Series	Series/DataFrame	Series/DataFrame
# Custom function	Yes	Yes	Usually no
# Row-wise processing	Per value	Yes, with axis=1	No Python row loop
# Performance	Depends on operation	Often slower	Usually fastest
# Best use	Lookup mapping	Complex logic	Column calculations


# 3. np.where() – First choice for if/else
# np.where() is useful when you want to create a column based on a condition.

df["order_category"] = np.where(df["order_total"] >= 1500, "High Value", "Regular")


df = pd.DataFrame({"amount": [50.0, 250.0, None, 200.0, 201.0]})


def label(amount):
    if pd.isna(amount):
        return "unknown"
    else:
        return "large" if amount > 200 else "small"


slow = df["amount"].apply(label)

fast = pd.Series(
    np.select(
        [df["amount"].isna(), df["amount"] > 200], ["unknown", "large"], default="small"
    ),
    index=df.index
)

print(slow.tolist())
print(fast.tolist())
print("same:", slow.tolist() == fast.tolist())