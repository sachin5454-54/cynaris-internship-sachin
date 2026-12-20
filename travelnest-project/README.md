# TravelNest Data Analysis Findings

## Data Audit

- Orders: 600 rows, 13 columns, 0 duplicates, 0 nulls
- Customers: 200 rows, 10 columns, 0 duplicates, 0 nulls
- Products: 50 rows, 7 columns, 0 duplicates, 0 nulls
- Date range: 2023-01-02 to 2024-12-31, 0 bad dates

## Key Findings

- Total revenue: INR 396.88 crore
- Average order value: INR 66.15 lakh
- Top revenue category: IT Hardware
- Most orders category: Packaging (74 orders)
- On-time delivery: 77.5%
- Repeat buyers: 37.83%
- Churned customers: 6 out of 200
- Top cities: Pune (39), Mumbai (38)
- Top acquisition channel by revenue: App
- Average product margin: 58.62%
- Highest margin product: Product_39 (Beauty, 70.06%)

## Recommendation

- Improve on-time delivery from 77.5% to 90%+
- Focus repeat buyer programs, currently only 37.83%
- Push IT Hardware and Beauty margin products

## Criterion Mapping

| Criterion                                   | Week   | Evidence                                                                                                | Status        |
| ------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------- | ------------- |
| Data inventory: shape, types, date range    | Week 1 | audit.py, audit_report.txt, README Data Audit section                                                   | Done          |
| Duplicates and nulls check                  | Week 1 | audit_report.txt, data/data_quality_summary.csv                                                         | Done, 0 found |
| Cleaning and clean files                    | Week 1 | clean.py                                                                                                | Done          |
| Outlier detection                           | Week 1 | data/outliers.csv                                                                                       | Done          |
| Before and after summary                    | Week 1 | data/data_quality_summary.csv                                                                           | Done          |
| Revenue analysis and charts                 | Week 1 | analysis.py, charts.py, chart_monthly_revenue.png, chart_revenue_category.png, chart_customers_city.png | Done          |
| Criteria that cannot be met with given data | Week 1 | None found during audit                                                                                 | No flag       |

Flag note: No Week 1 criterion was found unmet due to missing data in the audit.

## File Inventory and Deliverable Support

| File                     | Contains                                                                                 | Quality problems                                                        | Supports                                                                                    |
| ------------------------ | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| da_b2b_orders.csv        | 600 rows, 13 columns, order dates 2023-01-01 to 2024-12-31, customer and revenue details | 0 duplicates, 0 nulls, revenue outliers found and saved in outliers.csv | Cohort heatmap, retention rates, highest-LTV cohort                                         |
| da_customer_profiles.csv | 200 rows, 10 columns, customer, city and acquisition channel details                     | 0 duplicates, 0 nulls                                                   | Cohort assignment, retention rates, highest-LTV cohort, acquisition channel recommendations |
| da_product_catalogue.csv | 50 rows, 7 columns, product and category details                                         | 0 duplicates, 0 nulls                                                   | Revenue by category analysis, product context for LTV. Not directly used for cohort dates   |

## Brief Restatement

1. We need to group customers by the month of their first order and see how many of them come back in later months. Quote: "Cohort heatmap with 12 monthly cohorts"
2. We need to calculate those return rates carefully so they are accurate enough to trust. Quote: "retention rates accurate to ±1%"
3. We need to find which cohort brings in the most lifetime revenue and support that finding with statistics. Quote: "highest-LTV cohort identified with statistical justification"
4. We need to suggest three ways to bring in new customers, based on evidence in the data. Quote: "3 acquisition channel recommendations backed by data"
5. We need to first check the orders, customer, and product files provided to us for their contents and quality problems. Quote: "Inventory the TravelNest OTA data pack"

## Task 3: Acceptance Criteria Mapping

| Criterion                                                    | Week   | Evidence that will prove it                                                             | Status              |
| ------------------------------------------------------------ | ------ | --------------------------------------------------------------------------------------- | ------------------- |
| Cohort heatmap with 12 monthly cohorts                       | Week 2 | charts.py cohort function, chart_cohort_heatmap.png                                     | Planned, can be met |
| Retention rates accurate to ±1%                              | Week 2 | Retention table output from analysis.py, checked against da_b2b_orders.csv totals       | Planned, can be met |
| Highest-LTV cohort identified with statistical justification | Week 2 | LTV by cohort output and statistical test in analysis.py, summary in README             | Planned, can be met |
| 3 acquisition channel recommendations backed by data         | Week 3 | Channel summary from da_customer_profiles.csv, channel chart, recommendations in README | Planned, can be met |

Flag: No criterion found that cannot be met with the given data, because orders have dates, customer, and revenue, and customers have channel details.
