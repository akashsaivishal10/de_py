# Pandas Grouping & Aggregations – Split, Apply, Combine

# GroupBy = Split + Apply + Combine

# In Pandas, groupby() helps us divide a large DataFrame into smaller groups,
# perform calculations on each group, and combine the results into a summary DataFrame.

#     Step	Meaning	Pandas operation
# 1. Split	Divide rows into groups	groupby()
# 2. Apply	Calculate something for each group	sum(), count(), mean()
# 3. Combine	Collect results into one DataFrame	Automatically done by Pandas
# Step 1: Create the DataFrame
import pandas as pd

df = pd.DataFrame(
    {
        "order_id": ["ORD-0001", "ORD-0002", "ORD-0003", "ORD-0004", "ORD-0005"],
        "order_status": ["paid", "refunded", "paid", "cancelled", "paid"],
        "order_total": [612.07, 446.70, 1104.32, 339.90, 261.73],
    }
)

print(df)

# Step 2: Split the rows using groupby()

groups = df.groupby("order_status")
print(groups)

# Step 3: Apply aggregation Now calculate the number of orders and total sales for each status.

result = df.groupby("order_status").agg(
    order_count=("order_id", "count"), total_amount=("order_total", "sum")
)

print(result)

# Step 4: Combine
# Pandas automatically combines all the group results into one DataFrame.
# - Original DataFrame: 5 rows.
# - Grouped DataFrame: 3 rows.
# - Each output row represents one order status.
# This is called a change in grain.

# Before: One row represents one order.

# After: One row represents one order status.

# 2. Important aggregation functions
# These are commonly used in Data Engineering.
# Function	Purpose	Example
# count()	Count non-null values	Number of orders
# sum()	Add values	Total sales
# mean()	Calculate average	Average order amount
# min()	Find minimum	Lowest order amount
# max()	Find maximum	Highest order amount
# median()	Find middle value	Median order amount
# nunique()	Count unique values	Unique customers


# 3. What is agg()?
# agg() means aggregation.

# It allows us to calculate multiple statistics in a single operation.

summary = df.groupby("order_status").agg(
    total_orders=("order_id", "count"),
    total_sales=("order_total", "sum"),
    average_sales=("order_total", "mean"),
    minimum_sales=("order_total", "min"),
    maximum_sales=("order_total", "max")
)

print(summary)

# 4. Important difference: groupby() vs transform()
# This is an important concept for Data Engineers.

# groupby() reduces the number of rows.
# transform() keeps the original number of rows.

