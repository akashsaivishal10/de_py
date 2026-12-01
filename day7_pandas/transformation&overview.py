import pandas as pd
import numpy as np

df = pd.DataFrame(
    {
        "order_id": ["ORD-0001", "ORD-0002", "ORD-0003", "ORD-0004", "ORD-0005"],
        "order_status": ["paid", "refunded", "paid", "cancelled", "paid"],
        "order_total": [612.07, 446.70, 1104.32, 339.90, 261.73],
    }
)

status_mapping = {"paid": 1, "refunded": 2, "cancelled": 3}
#  What does a transform do?
# A transformation creates a new column using existing columns.
# For example:
# - Existing column: order_total
# - Calculation: order_total * 0.18
# - New column: tax

df["tax"] = df["order_total"] * 0.18
print(df)
# Why is this called vectorized?

# Because pandas performs the operation across the whole column without you writing a Python loop.

# Traditional Python loop

# tax=[]
# for amount in df["order_total"]:
#     tax.append(amount*0.18)

# # Vectorized pandas
# df["tax"] = df["order_total"] * 0.18

# assign() – Create a gross column
# Finance now asks for the total amount including tax.

# Formula: Gross = Order Total + Tax

# Method 1: Using normal assignment
df["gross"] = df["order_total"] + df["tax"]
# Method 2: Using assign()

df = df.assign(gross=df["order_total"] + df["tax"])
print(df)

# Method 3: Using a lambda expression

df = df.assign(gross=lambda x: x["order_total"] + x["tax"])

df = df.assign(
    tax=lambda x: x["order_total"] * 0.18, gross=lambda x: x["order_total"] + x["tax"]
)

# map() – Convert status words into numbers
# Finance wants a numerical severity value for each order status.

df["severity"] = df["order_status"].map(status_mapping)
print(df[["order_status", "severity"]])


# where() – Create a size label Business rule:
# - Order total greater than 500 → large
# - Otherwise → small

df["size"] = np.where(df["order_total"] > 500, "large", "small")
print(df[["order_total", "size"]])

# np.select() – Apply multiple conditions

conditions = [df["order_total"] >= 1000, df["order_total"] >= 500]

choices = ["premium", "medium"]

df["size"] = np.select(conditions, choices, default="small")

print(df[["order_total", "size"]])

# 8. pd.cut() – Create categories using ranges

df["size"] = pd.cut(
    df["order_total"],
    bins=[0, 500, 1000, float("inf")],
    labels=["small", "medium", "large"],
)
print(df[["order_total", "size"]])