# merge() – Join two DataFrames using a common column.
# concat() – Combine DataFrames by stacking rows or columns.
# combine_first() – Fill missing values in one DataFrame using another.

import pandas as pd
# Step 1: Create the DataFrames
df_orders = pd.DataFrame({
    "order_id": ["ORD-0001", "ORD-0002", "ORD-0003",
                 "ORD-0004", "ORD-0005"],
    "order_status": ["paid", "refunded", "paid",
                     "cancelled", "paid"],
    "order_total": [612.07, 446.70, 1104.32, 339.90, 261.73]
})

df_payments = pd.DataFrame({
    "order_id": ["ORD-0001", "ORD-0002", "ORD-0003", "ORD-0005"],
    "method": ["netbanking", "upi", "netbanking", "card"],
    "amount": [612.07, 446.70, 1104.32, 261.73]
})
# Step 2: Perform a Left Join
df_result = pd.merge(df_orders,df_payments,on="order_id",how="left")
# Important: how="left" preserves all rows from the left DataFrame (df_orders).
print(df_result)
# Step 3: Understand different JOIN types
# Only matching records
df_inner = pd.merge(df_orders,df_payments,on="order_id",how="inner")
# All payments
df_right = pd.merge(df_orders,df_payments,on="order_id",how="right")
# All records from both tables
df_outer = pd.merge(df_orders,df_payments,on="order_id",how="outer")


# 2. The most dangerous mistake – Duplicate rows Suppose one order has two payment records.

df_payments_duplicate = pd.DataFrame({
    "order_id": ["ORD-0001", "ORD-0001", "ORD-0002"],
    "method": ["card", "upi", "card"],
    "amount": [300, 312.07, 446.70]
})

result = df_orders.merge(
    df_payments_duplicate,
    on="order_id",
    how="left"
)

print(result)
print("Rows:", len(result))
# What happens?
# ORD-0001 appears twice because it has two matching payment records.
# This is called a one-to-many join.
print(result["order_total"].sum())
# The order total for ORD-0001 is counted twice.
# This can inflate revenue and other business metrics.
# Always validate your joins

result = df_orders.merge(
    df_payments,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# Validation	Meaning
# one_to_one	One matching row on each side
# one_to_many	One left row can match multiple right rows
# many_to_one	Multiple left rows can match one right row
# many_to_many	Multiple rows can match multiple rows
# 3. concat() – SQL UNION ALL
# Use concat() when you have datasets with the same structure and want to stack them.

jan_orders =pd.DataFrame({
    "order_id": ["ORD-001", "ORD-002"],
    "amount": [100, 200]
})
feb_orders = pd.DataFrame({
    "order_id": ["ORD-003", "ORD-004"],
    "amount": [300, 400]
})

all_orders =pd.concat([jan_orders,feb_orders],ignore_index=True)
print(all_orders)

# 4. combine_first() – Fill missing values
# Imagine two customer datasets.

df_old = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["Akash", None, "Rahul"],
    "city": ["Hyderabad", "Delhi", None]
}).set_index("customer_id")

df_new = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["Akash", "Vishal", "Rahul"],
    "city": ["Bangalore", "Delhi", "Chennai"]
}).set_index("customer_id")

result =df_old.combine_first(df_new)
print(result)


df_employees = pd.DataFrame({
    "emp_id": ["E101", "E102", "E103", "E104", "E105"],
    "employee_name": ["Akash", "Rahul", "Priya", "Kiran", "Sneha"],
    "department": ["IT", "HR", "Finance", "IT", "Sales"]
})

df_salary = pd.DataFrame({
    "emp_id": ["E101", "E102", "E104", "E106"],
    "salary": [50000, 45000, 55000, 60000],
    "payment_status": ["Paid", "Paid", "Paid", "Paid"]
})

# 2. Perform an outer join with indicator=True

audit = df_salary.merge(df_employees,on="emp_id",how="outer",indicator=True)
print(f"audit {audit}")

# 3. Count matching and unmatched records
print(audit["_merge"].value_counts())

# What if the 2 key columns never match?

df_customers = pd.DataFrame({
    "customer_id": ["C101", "C102", "C103", "C104", "C105"],
    "full_name": ["Akash", "Rahul", "Priya", "Sneha", "Kiran"],
    "is_current": [True, True, False, True, True]
})

df_orders = pd.DataFrame({
    "order_id": ["O001", "O002", "O003", "O004", "O005"],
    "user_id": ["C101", "C102", "C103", "C106", "C104"],
    "amount": [500, 800, 300, 900, 400]
})
current = df_customers[
    df_customers["is_current"]
][["customer_id", "full_name"]]
cm = df_orders.merge(
    current,
    left_on="user_id",
    right_on="customer_id",
    how="left",
    indicator=True
)

print(cm)