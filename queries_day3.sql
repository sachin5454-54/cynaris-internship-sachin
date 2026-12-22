-- Week 1 Day 3: SQL Aggregations, GROUP BY & HAVING
-- Table used: sales(order_id, customer_id, region, category, amount, order_date)

-- Query 1: Total number of orders
SELECT COUNT(*) AS total_orders
FROM sales;

-- Query 2: Total sales amount by region
SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- Query 3: Average order value by category
SELECT category, AVG(amount) AS avg_order_value
FROM sales
GROUP BY category
ORDER BY avg_order_value DESC;

-- Query 4: Maximum and minimum order amount by region
SELECT region,
       MAX(amount) AS max_order,
       MIN(amount) AS min_order
FROM sales
GROUP BY region;

-- Query 5: Number of orders and total sales by category
SELECT category,
       COUNT(*) AS total_orders,
       SUM(amount) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;

-- Query 6: Monthly total sales
SELECT DATE_TRUNC('month', order_date) AS month,
       SUM(amount) AS monthly_sales,
       COUNT(*) AS total_orders
FROM sales
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;

-- Query 7: Regions with total sales greater than 100000
SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region
HAVING SUM(amount) > 100000
ORDER BY total_sales DESC;

-- Query 8: Categories with average order value greater than 5000
SELECT category, AVG(amount) AS avg_order_value
FROM sales
GROUP BY category
HAVING AVG(amount) > 5000
ORDER BY avg_order_value DESC;

-- Query 9: Window function - running total of sales by order date
SELECT order_id,
       order_date,
       amount,
       SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM sales
ORDER BY order_date;