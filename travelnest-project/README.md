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
