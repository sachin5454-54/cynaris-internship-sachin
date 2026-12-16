import pandas as pd
import os

os.makedirs("travelnest-project/data/cleaned", exist_ok=True)

orders = pd.read_csv("travelnest-project/data/da_b2b_orders.csv")
customers = pd.read_csv("travelnest-project/data/da_customer_profiles.csv")
products = pd.read_csv("travelnest-project/data/da_product_catalogue.csv")

orders.columns = orders.columns.str.strip()
customers.columns = customers.columns.str.strip()
products.columns = products.columns.str.strip()

orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
customers["First_Purchase_Date"] = pd.to_datetime(customers["First_Purchase_Date"], errors="coerce")
customers["Last_Purchase_Date"] = pd.to_datetime(customers["Last_Purchase_Date"], errors="coerce")

print("Invalid order dates:", orders["order_date"].isna().sum())
print("Invalid first purchase dates:", customers["First_Purchase_Date"].isna().sum())
print("Invalid last purchase dates:", customers["Last_Purchase_Date"].isna().sum())

print("Duplicate order_id:", orders["order_id"].duplicated().sum())
print("Duplicate Customer_ID:", customers["Customer_ID"].duplicated().sum())
print("Duplicate Product_ID:", products["Product_ID"].duplicated().sum())

orders = orders.drop_duplicates(subset=["order_id"])
customers = customers.drop_duplicates(subset=["Customer_ID"])
products = products.drop_duplicates(subset=["Product_ID"])

print("\nOrders date range:", orders["order_date"].min(), "to", orders["order_date"].max())
print("Customers first purchase range:", customers["First_Purchase_Date"].min(), "to", customers["First_Purchase_Date"].max())
print("\nRepeat buyer rate %:")
print((orders["repeat_buyer"].mean() * 100).round(2))
print("\nChurn rate %:")
print((customers["Churned"].mean() * 100).round(2))
print("\nOrders category counts:")
print(orders["category"].value_counts())
print("\nCustomer acquisition channel counts:")
print(customers["Acquisition_Channel"].value_counts())

orders.to_csv("travelnest-project/data/cleaned/orders_cleaned.csv", index=False)
customers.to_csv("travelnest-project/data/cleaned/customers_cleaned.csv", index=False)
products.to_csv("travelnest-project/data/cleaned/products_cleaned.csv", index=False)

print("\nCleaned files saved in travelnest-project/data/cleaned")
print("Final rows orders, customers, products:", len(orders), len(customers), len(products))