# 1. What is Data Cleaning?
# Data cleaning means identifying and correcting inaccurate, incomplete, duplicated, or inconsistent data.

import pandas as pd

data = {
    "customer_id": [101, 102, 103, 104, 104],
    "customer_name": [" Akash ", "Rahul", None, "Priya", "Priya"],
    "age": [25, None, 30, 28, 28],
    "salary": ["50000", "60000", "invalid", "70000", "70000"],
    "city": ["Delhi", "mumbai", "HYDERABAD", "Delhi", "Delhi"]
}
#    customer_id customer_name   age   salary       city
# 0          101        Akash   25.0    50000      Delhi
# 1          102         Rahul   NaN    60000     mumbai
# 2          103           NaN  30.0  invalid  HYDERABAD
# 3          104         Priya  28.0    70000      Delhi
# 4          104         Priya  28.0    70000      Delhi
df = pd.DataFrame(data)

print(df)

# 2. Handling Missing Values
# Missing values are very common in real-world datasets.

# Pandas provides:
# - isnull()
# - notnull()
# - isna()
# - notna()
# - dropna()
# - fillna()

# 2.1 isnull() Identify missing values
print(df.isnull())
# 2.2 Count missing values
print(df.isnull().sum())
# 2.3 Find rows containing missing values
print(df.isnull().any(axis=1))
# axis=0: Check column-wise.
# axis=1: Check row-wise.
# any(): Returns True if at least one value is missing.

# 2.4 Remove missing values using dropna()
df_clean = df.dropna() #This removes rows containing at least one missing value.

# You can also remove rows only when a particular column is missing:
df_clean = df.dropna(subset=["customer_name"])
# 2.5 Fill missing values using fillna()
# Fill missing age with a fixed value:

df["age"] =df["age"].fillna(0)
# Fill missing age with the average:
df["age"] = df["age"].fillna(df["age"].mean())
# Fill missing age with the median:
df["age"] = df["age"].fillna(df["age"].median())
# Fill missing customer names:
df["customer_name"] = df["customer_name"].fillna("Unknown")

# 3. Removing Duplicate Records
# Duplicates can cause incorrect reporting and double counting.

# 3.1 Identify duplicates
print(df.duplicated())
# 3.2 Count duplicate rows
print(df.duplicated().sum())
# 3.3 Display duplicate records
print(df[df.duplicated()])
# 3.4 Remove duplicates
df = df.drop_duplicates()
# 3.5 Remove duplicates based on a specific column

df = df.drop_duplicates(
    subset=["customer_id"],
    keep="first"
)

# 4. String Cleaning
# Real-world data frequently contains unwanted spaces, inconsistent casing, and unwanted characters.

# Pandas provides the .str accessor.
# 4.1 Remove leading and trailing spaces

df["customer_name"] = df["customer_name"].str.strip()
# 4.2 Convert text to lowercase
df["city"] = df["city"].str.lower()
# 4.3 Convert text to uppercase
df["city"] = df["city"].str.upper()
# 4.4 Convert first letter to uppercase
df["city"] = df["city"].str.title()
# 4.5 Replace unwanted characters
df["customer_name"] = df["customer_name"].str.replace(
    "@",
    "",
    regex=False
)
# 4.6 Remove multiple spaces
df["customer_name"] = df["customer_name"].str.replace(
    r"\s+",
    " ",
    regex=True
)
# 4.7 Check string length
df["name_length"] = df["customer_name"].str.len()

# 5. Type Casting in Pandas Type casting means converting a column from one data type to another.
# String → Integer
# String → Float
# String → DateTime
# Integer → String
# Float → Integer
# Object → Category
data = {
    "order_id": ["101", "102", "103"],
    "amount": ["1000.50", "2000.75", "3000.25"],
    "order_date": ["2026-11-25", "2026-11-26", "2026-11-27"]
}

df = pd.DataFrame(data)

print(df.dtypes)

# 5.1 astype() – Basic type conversion
# Convert string to integer:

df["order_id"] = df["order_id"].astype("int64")
# Convert string to float:
df["amount"] = df["amount"].astype("float64")
# Convert integer to string:
# df["order_id"] = df["order_id"].astype("string")

# 5.2 pd.to_numeric() – Convert values to numeric
# This is especially useful when processing messy source data.

df = pd.DataFrame({
    "salary": ["50000", "60000", "invalid", "70000"]
})

df["salary"] = pd.to_numeric(
    df["salary"],
    errors="coerce"
)

print(df)

# raise	Raise an error (default)
# coerce	Invalid values become NaN
# ignore	Deprecated in recent pandas versions; avoid using it

# 5.3 pd.to_datetime() – Convert strings into dates
# Very important when working with incremental loads and date-based transformations.

df = pd.DataFrame({
    "order_date": [
        "2026-11-25",
        "2026-11-26",
        "invalid_date"
    ]
})

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

print(df) #NaT means Not a Time.
# 5.4 Nullable Integer Types
df = pd.DataFrame({
    "customer_id": [101, 102, None, 104]
})
df["customer_id"] = df["customer_id"].astype("Int64")

print(df.dtypes)
# 5.5 Convert columns into category dtype
df = pd.DataFrame({
    "city": ["Delhi", "Mumbai", "Delhi", "Hyderabad", "Mumbai"]
})

df["city"] = df["city"].astype("category")

# 7. Data Validation
# Cleaning is not complete until you validate the result.

print(df.info())
print(df.dtypes)
print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.describe())    