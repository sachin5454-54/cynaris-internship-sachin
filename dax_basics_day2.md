# Week 3 Day 2 - DAX Basics

Table used: Sales(OrderDate, Region, Category, Revenue, Cost)
Note: Change Sales, Revenue, Cost names if your Power BI table is different.

## 1. CALCULATE() - apply filters on measures

Total Sales =
SUM(Sales[Revenue])

North Region Sales =
CALCULATE([Total Sales], Sales[Region] = "North")

Electronics Sales 2024 =
CALCULATE(
[Total Sales],
Sales[Category] = "Electronics",
Sales[OrderDate] >= DATE(2024, 1, 1),
Sales[OrderDate] <= DATE(2024, 12, 31)
)

## 2. YTD Sales using DATESYTD()

Sales YTD =
CALCULATE([Total Sales], DATESYTD(Sales[OrderDate]))

## 3. Running Total using EARLIER()

Running Total Sales =
CALCULATE(
SUM(Sales[Revenue]),
FILTER(
ALL(Sales),
Sales[OrderDate] <= EARLIER(Sales[OrderDate])
)
)

Note: EARLIER() works only in row context, so this is made as a calculated column.

## 4. Calculated column for Profit Margin %

Profit =
Sales[Revenue] - Sales[Cost]

Profit Margin % =
DIVIDE(Sales[Revenue] - Sales[Cost], Sales[Revenue])

## 5. Context Transition - explanation

Row Context: one row at a time. Used in calculated columns.
Filter Context: all filters from slicers, visuals and report pages. Used in measures.

Context Transition means CALCULATE() takes the current row values and converts them into filter context.
Example: In a calculated column, CALCULATE([Total Sales], Sales[Region] = EARLIER(Sales[Region]))
will calculate sales only for that row's region, not for the full table.
