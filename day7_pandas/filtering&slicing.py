# 1. What is filtering?
# Filtering means selecting only the rows that satisfy a particular condition.
# It is similar to the SQL WHERE clause.
# SELECT *
# FROM orders
# WHERE order_status = 'paid';
# in pandas
# df_orders[df_orders["order_status"] == "paid"]

import pandas as pd

json_data = pd.read_json("data.json")

json_data["order_date"] = pd.to_datetime(json_data["order_date"])

# print(json_data.shape)
# print(json_data.head())
# print(json_data.info())
# print(json_data.dtypes)

# paid_orders = json_data[json_data["order_status"]=='paid']
# big_orders = json_data[json_data["order_total"]>500]
result = json_data[(json_data["order_status"]=='paid')& (json_data["order_total"]>500)]
# print(paid_orders)
# print(result)




small = json_data.head(8)
mask = small["order_status"]=='paid'
result = small.loc[mask]

mask = small["order_status"].isin(
    ["paid", "refunded"]
)
mask = small["order_total"].between(300, 450)

result = small.loc[mask]

print(result)


# 11. Pandas filtering vs SQL cheat sheet
# Requirement	Pandas	SQL
# Equal	==	=
# Not equal	!=	<>
# AND	&	AND
# OR	\|	OR
# Multiple values	isin()	IN
# Exclude values	~isin()	NOT IN
# Range	between()	BETWEEN
# Missing	isna()	IS NULL
# Not missing	notna()	IS NOT NULL
# Starts with	str.startswith()	LIKE 'text%'



