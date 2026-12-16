# TravelNest Data Audit Report

Week 1 Day 2 - Data Audit and Cleaning

## Files Audited

| File                     | Rows | Columns | Missing Values | Duplicate Rows |
| ------------------------ | ---- | ------- | -------------- | -------------- |
| da_b2b_orders.csv        | 600  | 13      | 0              | 0              |
| da_customer_profiles.csv | 200  | 10      | 0              | 0              |
| da_product_catalogue.csv | 50   | 7       | 0              | 0              |

## Columns

Orders: order_id, order_date, buyer_id, industry, category, quantity,
unit_price, total_value, payment_terms_days, discount_pct,
delivery_days, returned, repeat_buyer

Customers: Customer_ID, City, Age_Band, Gender, Acquisition_Channel,
First_Purchase_Date, Total_Orders, Total_Revenue, Last_Purchase_Date, Churned

Products: Product_ID, Name, Category, MRP, COGS, Stock_Units, Avg_Monthly_Sales

## Data Type Issues Found

- order_date, First_Purchase_Date, Last_Purchase_Date were stored as text (str).
- Converted all three to datetime in clean.py. Invalid dates after conversion: 0.

## Cleaning Done (clean.py)

- Stripped extra spaces from column names.
- Converted date columns to datetime format.
- Checked duplicate IDs: order_id 0, Customer_ID 0, Product_ID 0.
- Saved cleaned files to data/cleaned/: orders_cleaned.csv,
  customers_cleaned.csv, products_cleaned.csv.
- Final rows after cleaning: 600, 200, 50. No rows removed.

## Key Findings

- Orders period: 2023-01-02 to 2024-12-31.
- Customer first purchase period: 2024-07-14 to 2026-05-30.
- Repeat buyer rate in orders: 37.83%.
- Customer churn rate: 3.0% (6 of 200 customers).
- Top order category: Packaging (74 orders). Lowest: Textiles (49).
- Top acquisition channel: Website (57), then App (51),
  Offline (49), Marketplace (43).

## Critical Data Mismatches

1. ID mismatch: orders use buyer_id format BUY-0160, customers use
   Customer_ID format C1, C2. There is no common key, so orders and
   customers cannot be joined directly. They will be analysed separately.
2. Date period mismatch: orders cover 2023-2024, customer first
   purchases cover 2024-2026 including future dates. Cohort analysis
   must note this limitation.
3. Only possible link: orders category matches products Category.

## Conclusion

Data is clean with no missing values or duplicates. Main work was
date type conversion. Analysis will proceed separately for orders
(repeat buyer) and customers (churn and cohort).
