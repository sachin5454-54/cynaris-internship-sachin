import pandas as pd
files = {
    "orders": "travelnest-project/data/da_b2b_orders.csv",
    "customers": "travelnest-project/data/da_customer_profiles.csv",
    "products": "travelnest-project/data/da_product_catalogue.csv",
}
with open("travelnest-project/audit_report.txt", "w", encoding="utf-8") as report:
    for name, path in files.items():
        df = pd.read_csv(path)
        text = f"\n{name.upper()}\nShape: {df.shape}\nColumns: {list(df.columns)}\nDuplicates: {df.duplicated().sum()}\nNulls:\n{df.isnull().sum()}\nDtypes:\n{df.dtypes}\n"
        print(text)
        report.write(text)
print("Audit done. Report saved.")
