import pandas as pd 

data = {
    "order_id": ["101", "102", "103", "103", "104"],
    "customer_name": [
        " Akash ",
        "RAHUL",
        "Priya ",
        "Priya ",
        None
    ],
    "amount": [
        "1000.50",
        "2000",
        "invalid",
        "invalid",
        "3000"
    ],
    "order_date": [
        "2026-11-25",
        "2026-11-26",
        "2026-11-27",
        "2026-11-27",
        "invalid"
    ],
    "city": [
        "delhi",
        "MUMBAI",
        "hyderabad",
        "hyderabad",
        "Delhi"
    ]
}

df= pd.DataFrame(data)
# 2. Remove duplicate orders
df =df.drop_duplicates(subset=["order_id"],keep="last")
# 3. Clean customer names
df["customer_name"] = df["customer_name"].str.strip().str.title().fillna("Unknown")

# 4. Standardize city names
df["city"] -=df["city"].str.strip().str.title()

# 5. Convert order ID
df["order_id"] =df["order_id"].astype("Int64")
# 6. Convert amount to numeric
df["amount"] = pd.to_numeric(df["amount"],errors="coerce")
# 7. Convert date
df["order_date"] = pd.to_datetime(df["order_date"],errors="coerce")

# 8. Validate data
print(df.info())
print(df.isnull().sum())
print(df)