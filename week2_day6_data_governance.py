import pandas as pd

data = {
    "customer_id": [1, 2, 3, 4, 5, 6],
    "customer_email": ["a@gmail.com", None, "c@gmail.com", "d@gmail.com", "e@gmail.com", "f@gmail.com"],
    "age": [25, 17, 120, 30, 28, 35],
    "pan_number": ["ABCDE1234F", "BCDEF2345G", "CDEFG3456H", "ABCDE1234F", "EFGHI4567J", "FGHIJ5678K"],
    "order_date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05", "2026-01-06"],
    "ship_date": ["2026-01-02", "2026-01-01", "2026-01-04", "2026-01-05", "2026-01-06", "2026-01-07"],
    "amount": [1000, 500, -200, 2000, 1500, 800]
}
df = pd.DataFrame(data)
print(df)
print("Completeness, null email count:", df["customer_email"].isnull().sum())
print("Accuracy, age not in 18 to 100:", df[(df["age"] < 18) | (df["age"] > 100)]["customer_id"].tolist())

df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"] = pd.to_datetime(df["ship_date"])
print("Consistency, order after ship:", df[df["order_date"] > df["ship_date"]]["customer_id"].tolist())
print("Uniqueness, duplicate PAN:", df[df.duplicated("pan_number", keep=False)]["pan_number"].tolist())
print("Validity, negative amount:", df[df["amount"] < 0]["customer_id"].tolist())
df["load_delay_hours"] = [1, 1, 3, 1, 2, 5]
print("Timeliness, delay over 2 hours:", df[df["load_delay_hours"] > 2]["customer_id"].tolist())

pii_columns = {
    "customer_email": "confidential",
    "pan_number": "confidential",
    "customer_id": "internal",
    "age": "internal",
    "amount": "internal"
}
print("PII classification:", pii_columns)
print("\n--- Great Expectations Style Checks ---")
checks = [
    ("customer_id not null", df["customer_id"].notnull().all()),
    ("age between 18 and 100", df["age"].between(18, 100).all()),
    ("email not null", df["customer_email"].notnull().all()),
    ("amount minimum 0", (df["amount"] >= 0).all())
]
for name, result in checks:
    print(name, "PASS" if result else "FAIL")
print("\n--- Data Contract ---")
contract = {
    "id": "sales-orders-v1",
    "owner": "data-engineering",
    "consumer": "analytics-team",
    "sla": "99.5% freshness within 2 hours",
    "fields": {
        "customer_id": {"type": "int", "required": True},
        "customer_email": {"type": "string", "pii": True, "classification": "confidential"},
        "pan_number": {"type": "string", "pii": True, "classification": "confidential"},
        "age": {"type": "int", "minimum": 18, "maximum": 100},
        "amount": {"type": "number", "minimum": 0}
    }
}
print(contract)