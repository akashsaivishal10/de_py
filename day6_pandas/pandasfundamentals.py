# 1. What is Pandas?
# Pandas is a Python library for tables. A DataFrame is the table. A Series is 1 column.
# Pandas is a Python library used for data manipulation and analysis.
# It mainly provides two data structures:
# 1. Series – One-dimensional data (single column).
# 2. DataFrame – Two-dimensional data (rows and columns).
# 3. Creating a DataFrame
# There are multiple ways to create a DataFrame.

# Example 1: Using a dictionary
import pandas as pd
data = {
    "name": ["Rahul", "Priya", "Akash", "John"],
    "department": ["IT", "HR", "IT", "Finance"],
    "salary": [50000, 40000, 60000, 45000]
}

result = pd.DataFrame(data)
print(result)

# Example 2: Using a list of dictionaries
employees = [
    {"name": "Rahul", "salary": 50000},
    {"name": "Priya", "salary": 40000},
    {"name": "Akash", "salary": 60000}
]

emp_data = pd.DataFrame(employees)
print(emp_data)

# 2. What is a DataFrame?
# A DataFrame is a complete table containing rows and columns.
# For example, ShopKart has the following orders:
# order_id	customer	order_status	total
# 101	Rahul	Paid	1500
# 102	Priya	Cancelled	2000
# 103	Amit	Paid	3000
# 104	Sneha	Pending	1200

# This complete table is called a DataFrame in Pandas.

# 3. What is a Series?
# A Series is a single column of a DataFrame.


data = {
    "order_id": [101, 102, 103, 104],
    "customer": ["Rahul", "Priya", "Amit", "Sneha"],
    "order_status": ["Paid", "Cancelled", "Paid", "Pending"],
    "total": [1500, 2000, 3000, 1200]
}

df_orders = pd.DataFrame(data)

print(df_orders)
# For example, if you want only the customer column from the ShopKart table, Pandas returns a Series.
print(df_orders["customer"]) #Name: customer, dtype: str


# 4. What is an Index?
# An Index is a label used to identify each row in a DataFrame.
# 0    Rahul
# 1    Priya
# 2     Amit
# 3    Sneha

# 2. Understand the Plain Python code line by line

orders = [
    {"order_id": "ORD-0001", "order_status": "paid", "order_total": 612.07},
    {"order_id": "ORD-0002", "order_status": "refunded", "order_total": 446.70},
    {"order_id": "ORD-0003", "order_status": "paid", "order_total": 1104.32},
]

paid_total =0
for order in orders:
    if order["order_status"] =="paid":
        paid_total=paid_total + order["order_total"]
print("Plain Python paid total:", round(paid_total, 2))

# . Understand how the loop executes
# This is the most important part.
# Loop	Order ID	Status	Amount	Action
# 1	ORD-0001	paid	612.07	Add
# 2	ORD-0002	refunded	446.70	Skip
# 3	ORD-0003	paid	1104.32	Add
# Order 1: +612.07

# 612.07

# Order 2: Refunded (skip)

# 612.07

# Order 3: +1104.32

# 1716.39


# Final Paid Total
# 1716.39

# 4. Why do we need Pandas?
# Imagine instead of 3 orders, you receive:
# - 180 orders
# - 10,000 orders
# - 1 million orders
# With plain Python, you often need to write loops and conditions yourself for filtering, calculations, grouping, and other operations.

# Pandas provides ready-made methods to perform these operations more conveniently.

df_orders =pd.DataFrame(orders)
paid_total =df_orders.loc[df_orders["order_status"]=="paid","order_total"].sum()
# .loc[]: Selects rows and columns based on the condition.
# df_orders["order_status"] == "paid": Filters records where order status is paid.
# ["order_total"]: Selects only the order total column.
# .sum(): Adds all the paid order amounts.
print("Pandas paid total:", round(paid_total, 2))

orders = [
    {"order_id": 101, "order_status": "paid", "order_total": 2500.50},
    {"order_id": 102, "order_status": "pending", "order_total": 1500.00},
    {"order_id": 103, "order_status": "refunded", "order_total": 3200.75},
    {"order_id": 104, "order_status": "cancelled", "order_total": 1800.00},
    {"order_id": 105, "order_status": "paid", "order_total": 4500.25},
    {"order_id": 106, "order_status": "refunded", "order_total": 1200.50},
    {"order_id": 107, "order_status": "paid", "order_total": 3500.00},
    {"order_id": 108, "order_status": "refunded", "order_total": 800.25},
    {"order_id": 109, "order_status": "pending", "order_total": 2200.00},
    {"order_id": 110, "order_status": "refunded", "order_total": 1750.00}
]

refunded_orders = pd.DataFrame(orders)
# Task 1: Calculate the total of refunded orders.
refund_data = refunded_orders.loc[refunded_orders["order_status"]=="refunded","order_total"].sum()
# Task 2: Count how many paid orders are present.
paid_orders = refunded_orders.loc[refunded_orders["order_status"]=="paid","order_id"].count()
# Task 3: Find the highest order amount.
highest_amount = refunded_orders["order_total"].max()
count_category = refunded_orders["order_status"].value_counts()
average = refunded_orders["order_total"].mean()

print("refund data ",refund_data)
print("Paid Orders ",paid_orders)
print("Highest Amount ",highest_amount)
print("Count each category",count_category)
print("Average",average)


# Why is a Pandas column faster than a List of Dictionaries?
# The main reason is Memory Management + Data Storage + Vectorization.
# 1. List of Dictionaries – How does memory work?

orders = [
    {"order_id": 101, "order_total": 2500.50},
    {"order_id": 102, "order_total": 1500.00},
    {"order_id": 103, "order_total": 3200.75}
]
# orders (List)
#     |
#     |---- Dictionary 1
#     |       |---- order_id
#     |       |---- order_total
#     |
#     |---- Dictionary 2
#     |       |---- order_id
#     |       |---- order_total
#     |
#     |---- Dictionary 3
#             |---- order_id
#             |---- order_total

# Each dictionary is a separate Python object. The values are also represented using Python objects.

# This creates additional memory overhead.

# 2. Pandas Column – How does memory work?

df_orders = pd.DataFrame(orders)

print(df_orders["order_total"])

# Pandas stores numeric columns using NumPy arrays (for a typical numeric DataFrame).
# Pandas can process these values efficiently using optimized NumPy operations.
# For example, the order_total column can be represented internally as a contiguous array of 64-bit floating-point numbers.
# Pandas order_total column
# 2500.50
# 1500.00
# 3200.75
# One numeric array – values stored side by side

# 4. What does Vectorization mean?
# Normal Python approach
# Suppose you want to add 10% tax to every order.

for row in orders:
    row["order_total"] = row["order_total"] * 1.10
# Pandas approach

df_orders["order_total"] = (
    df_orders["order_total"] * 1.10
)

# Pandas/NumPy performs the calculation using optimized low-level operations.

# This is called Vectorization.
# 1. What is a dtype?
# dtype means Data Type.

# Every Pandas Series has a dtype that describes the type of values it contains.
df_orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104],
    "order_total": [2500.50, 1500.00, 3200.75, 1800.00],
    "order_status": ["paid", "pending", "refunded", "paid"],
    "order_count": [1, 2, 1, 3]
})

print(df_orders)
print(df_orders.dtypes)
print(df_orders["order_status"].dtype)
print(df_orders.info())

# How to convert one dtype into another?
# This is called Type Casting.

# Example: Convert order_id from integer to string.
df_orders["order_id"] =(df_orders["order_id"].astype("str"))

# The four dtypes you will meet first.

# dtype	Holds	In df_orders
# int64	Whole numbers	A count column, if you add one
# float64	Decimals	order_total
# object or str	Text	order_status (str in pandas 3, object in older pandas)
# category	A few repeating labels, stored compactly	order_status, if you convert it

# How to check memory usage?
print(
    "Memory before:",
    df_orders["order_status"].astype("object").memory_usage(deep=True)
)

print(
    "Memory after:",
    df_orders["order_status"].memory_usage(deep=True)
)

ids = pd.Series([101, 102, 103])
print("ids dtype:", ids.dtype)

ids_with_na = pd.Series([101, 102, None])
print("ids_with_na dtype:", ids_with_na.dtype)