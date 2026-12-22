-- Week 1 Day 4: SQL Subqueries & CTEs

-- Sample table for practice
CREATE TABLE IF NOT EXISTS sales (
    id INT,
    region VARCHAR(50),
    category VARCHAR(50),
    amount INT
);

INSERT INTO sales VALUES
(1, 'North', 'Electronics', 15000),
(2, 'North', 'Furniture', 8000),
(3, 'South', 'Electronics', 20000),
(4, 'South', 'Furniture', 5000),
(5, 'East', 'Electronics', 12000),
(6, 'East', 'Furniture', 3000);

-- 1. Non-correlated subquery: Above-average sales
SELECT * FROM sales
WHERE amount > (SELECT AVG(amount) FROM sales);

-- 2. Correlated subquery: Top performer per region
SELECT s1.* FROM sales s1
WHERE s1.amount = (
    SELECT MAX(s2.amount) FROM sales s2
    WHERE s2.region = s1.region
);

-- 3. Rewrite nested subquery as CTE using WITH
WITH avg_sales AS (
    SELECT AVG(amount) AS avg_amount FROM sales
)
SELECT s.* FROM sales s, avg_sales
WHERE s.amount > avg_sales.avg_amount;

-- 4. Chain 2 CTEs in a single query
WITH region_total AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
),
high_regions AS (
    SELECT * FROM region_total
    WHERE total_sales > 10000
)
SELECT * FROM high_regions
ORDER BY total_sales DESC;