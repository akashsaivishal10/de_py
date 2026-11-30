import pandas as pd

df_orders = pd.DataFrame(
    {
        "order_id": [101, 102, 103],
        "customer_id": ["C01", "C02", "C03"],
        "order_total": [2500, 1500, 3200],
        "status": ["Paid", "Pending", "Paid"],
    }
)

print(df_orders)
# Extract one Series
order_amount = df_orders["order_total"]
print(order_amount)
print(type(order_amount))
# Extract multiple columns (DataFrame)

selected_Columns= df_orders[["order_total","status"]]
print(type(selected_Columns))
print("selected columns ",selected_Columns)

# 3. Important differences
# Feature	Series	DataFrame
# Dimension	1D	2D
# Columns	One	Multiple
# Index	Yes	Yes
# Data types	Usually one	Can vary by column
# Example	df["order_total"]	df

# Shape
print(df_orders.shape)

# Number of rows
print(len(df_orders))

# Column names
print(df_orders.columns)

# Data types
print(df_orders.dtypes)

# First two rows
print(df_orders.head(2))

# Extract Series
print(df_orders["order_total"])

# Calculate total revenue
print(df_orders["order_total"].sum())

# Average order value
print(df_orders["order_total"].mean())

print(df_orders.dtypes)

print(df_orders.memory_usage(deep=True))

print(df_orders.memory_usage(deep=True).sum())

paid = df_orders.loc[df_orders["status"] == "paid"]

fresh = paid.reset_index(drop=True)

print(paid.index[:4].tolist())
print(fresh.index[:4].tolist())

print(fresh.loc[2, "order_id"], fresh.iloc[2]["order_id"])
