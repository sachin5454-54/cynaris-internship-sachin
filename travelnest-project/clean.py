import pandas as pd
o = pd.read_csv("travelnest-project/data/da_b2b_orders.csv")
c = pd.read_csv("travelnest-project/data/da_customer_profiles.csv")
p = pd.read_csv("travelnest-project/data/da_product_catalogue.csv")
before_o = (len(o), int(o.isnull().sum().sum()), int(o.duplicated().sum()))
before_c = (len(c), int(c.isnull().sum().sum()), int(c.duplicated().sum()))
before_p = (len(p), int(p.isnull().sum().sum()), int(p.duplicated().sum()))
o = o.drop_duplicates()
c = c.drop_duplicates()
p = p.drop_duplicates()
o["order_date"] = pd.to_datetime(o["order_date"], errors="coerce")
print("Bad dates:", o["order_date"].isnull().sum())
print("Orders:", before_o, "->", o.shape)
print("Customers:", before_c, "->", c.shape)
print("Products:", before_p, "->", p.shape)
# Outlier detection using IQR method, flag only, do not delete
outlier_idx = set()
for col in o.select_dtypes(include=["number"]).columns:
    if "id" in col.lower():
        continue
    q1 = o[col].quantile(0.25)
    q3 = o[col].quantile(0.75)
    iqr = q3 - q1
    if iqr == 0:
        continue
    mask = (o[col] < q1 - 1.5 * iqr) | (o[col] > q3 + 1.5 * iqr)
    outlier_idx.update(o[mask].index.tolist())
    print(col, "outliers:", int(mask.sum()))
o.loc[sorted(outlier_idx)].to_csv("travelnest-project/data/outliers.csv", index=False)
print("Total outlier rows:", len(outlier_idx))

summary = pd.DataFrame([
    {"Dataset": "Orders", "Rows Before": before_o[0], "Rows After": len(o), "Nulls Before": before_o[1], "Nulls After": int(o.isnull().sum().sum()), "Duplicates Before": before_o[2], "Duplicates After": int(o.duplicated().sum()), "Outlier Rows": len(outlier_idx)},
    {"Dataset": "Customers", "Rows Before": before_c[0], "Rows After": len(c), "Nulls Before": before_c[1], "Nulls After": int(c.isnull().sum().sum()), "Duplicates Before": before_c[2], "Duplicates After": int(c.duplicated().sum()), "Outlier Rows": ""},
    {"Dataset": "Products", "Rows Before": before_p[0], "Rows After": len(p), "Nulls Before": before_p[1], "Nulls After": int(p.isnull().sum().sum()), "Duplicates Before": before_p[2], "Duplicates After": int(p.duplicated().sum()), "Outlier Rows": ""},
])
summary.to_csv("travelnest-project/data/data_quality_summary.csv", index=False)
print(summary)
o.to_csv("travelnest-project/data/orders_clean.csv", index=False)
c.to_csv("travelnest-project/data/customers_clean.csv", index=False)
p.to_csv("travelnest-project/data/products_clean.csv", index=False)
print("Clean files saved")
