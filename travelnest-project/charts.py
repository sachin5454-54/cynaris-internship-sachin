import pandas as pd
import matplotlib.pyplot as plt
o = pd.read_csv("travelnest-project/data/orders_clean.csv", parse_dates=["order_date"])
c = pd.read_csv("travelnest-project/data/customers_clean.csv")
o.groupby("category")["total_value_inr"].sum().sort_values().plot(kind="barh", title="Revenue by Category")
plt.tight_layout(); plt.savefig("travelnest-project/chart_revenue_category.png"); plt.close()
o.set_index("order_date").resample("ME")["total_value_inr"].sum().plot(title="Monthly Revenue Trend")
plt.tight_layout(); plt.savefig("travelnest-project/chart_monthly_revenue.png"); plt.close()
c["City"].value_counts().plot(kind="bar", title="Customers by City")
plt.tight_layout(); plt.savefig("travelnest-project/chart_customers_city.png"); plt.close()
print("3 charts saved")
