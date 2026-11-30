import pandas as pd
import io 
import json 
csv_text = """order_id;user_id;status;amount
101;U001;paid;500
102;U002;refunded;700
103;U003;paid;900"""

csv_data =io.StringIO(csv_text)
data = pd.read_csv(csv_data,sep=";")

print("shape",data.shape)
print("Columns:", data.columns)
print("Data Types:")
print(data.dtypes)
print(data.head())

paid_orders =data[data["status"]=="paid"]
print(paid_orders)

# 3. Difference between comma, tab and spaces
# Separator	Python syntax	Meaning
# Comma	sep=","	Comma separated
# Semicolon	sep=";"	Semicolon separated
# Tab	sep="\t"	Tab separated
# Multiple spaces	sep=r"\s+"	One or more whitespace characters


print(pd.read_csv(io.StringIO("a\tb\n1\t2\n"), sep="\t").shape)
print(pd.read_csv(io.StringIO("a  b\n1   2\n"), sep=r"\s+").shape)

# How does JSON become rows?

json_data =pd.read_json("orders.json")
print(json_data)

# 4. What if JSON is already inside a Python variable?
# Sometimes you receive JSON data directly from an API instead of a file.

data = [
    {"order_id": 101, "user_id": "U001", "amount": 500},
    {"order_id": 102, "user_id": "U002", "amount": 700},
    {"order_id": 103, "user_id": "U003", "amount": 900}
]

# json_data1 =pd.read_json(data)
json_data1= pd.DataFrame(data)
print(json_data1)

# print(json_data1) ValueError: Invalid file path or buffer object type: <class 'list'>


# 6. What about nested JSON?

data = [
    {
        "order_id": 101,
        "user_id": "U001",
        "address": {
            "city": "Hyderabad",
            "state": "Telangana"
        }
    }
]
# To flatten this nested structure, use pd.json_normalize().

nested_json = pd.json_normalize(data)
print(nested_json)


# df = pd.read_json("customers.json", lines=True)
df = pd.read_json("customers.jsonl", lines=True)

print(df)

# For very large JSON Lines files, you can also process them in chunks:
for chunk in pd.read_json(
    "customers.jsonl",
    lines=True,
    chunksize=10000
):
 print(chunk.shape)
 
#  Format	Pandas reading method
# Normal JSON array	pd.read_json("file.json")
# JSON Lines / NDJSON	pd.read_json("file.jsonl", lines=True)
# JSON Lines in chunks	pd.read_json("file.jsonl", lines=True, chunksize=10000)

df_orders = pd.DataFrame({
    "order_id": ["ORD-001", "ORD-002", "ORD-003"],
    "order_date": ["2026-11-20", "2026-11-21", "2026-11-22"] #order_date    str
})

print(df_orders.dtypes)

# 2. Convert text into datetime

df_orders["order_date"] =pd.to_datetime(df_orders["order_date"])
#It converts date-like text into Pandas datetime values.
print(df_orders.dtypes)

# What if missing values are written as N/A or MISSING?
# Old systems write missing numbers as words. Unhandled, those words turn the column into text.


text_sentinels = """order_id,order_status,order_total
ORD-101,paid,120.50
ORD-102,pending,N/A
ORD-103,paid,MISSING
"""
df_sentinels = pd.read_csv(io.StringIO(text_sentinels), na_values=["N/A", "MISSING"])
print("na_values null count:\n", df_sentinels.isna().sum())

# What if the file starts with a banner?


text_with_banner = """# Export Date: 2026-10-09
# Source System: ShopKart Billing
order_id,order_status,order_total
ORD-0001,paid,612.07
ORD-0002,refunded,446.70
"""
df_skipped = pd.read_csv(io.StringIO(text_with_banner), skiprows=2)
print("skipped shape and columns:", df_skipped.shape, df_skipped.columns.tolist())