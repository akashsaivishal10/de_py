import pandas as pd
keep = pd.DataFrame({
    "order_id": ["O-1", "O-2", "O-3", "O-4", "O-5"],
    "order_status": [
        "Paid", " paid ", "PENDING", "paid", None
    ],
    "order_total": [
        "120.50", "80", "45.00", "N/A", None
    ],
})


print(keep.isna().sum()) 

keep["order_total"] = pd.to_numeric(keep["order_total"],errors="coerce")


keep["order_status"] = keep["order_status"].str.strip().str.title().fillna("Unknown")

result = keep
print(result)