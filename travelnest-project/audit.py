import pandas as pd

files = [
    "travelnest-project/data/da_b2b_orders.csv",
    "travelnest-project/data/da_customer_profiles.csv",
    "travelnest-project/data/da_product_catalogue.csv",
]

for path in files:
    print("\n" + "=" * 70)
    print(path)
    df = pd.read_csv(path)
    print("Rows, Columns:", df.shape)
    print("\nColumn names:")
    print(list(df.columns))
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nDuplicate full rows:", df.duplicated().sum())
    print("\nFirst 3 rows:")
    print(df.head(3).to_string())