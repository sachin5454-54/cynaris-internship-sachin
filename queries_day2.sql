-- Week 1 Day 2: SQL Joins
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;

CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, customer_name TEXT, city TEXT);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, product TEXT, amount INTEGER);
CREATE TABLE employees (emp_id INTEGER PRIMARY KEY, emp_name TEXT, manager_id INTEGER);

INSERT INTO customers VALUES (1,'Asha','Bengaluru'),(2,'Ravi','Chennai'),(3,'Meera','Hyderabad'),(4,'Kiran','Pune');
INSERT INTO orders VALUES (101,1,'Laptop',55000),(102,1,'Mouse',1200),(103,2,'Keyboard',2500),(104,3,'Monitor',15000),(105,99,'Headphones',3000);
INSERT INTO employees VALUES (1,'Anita',NULL),(2,'Rahul',1),(3,'Sneha',1),(4,'Vikram',2);
-- Kiran has no order. Order 105 has no customer. Intentional for JOIN difference.

-- 1 INNER JOIN: only matches, 4 rows
SELECT c.customer_name, c.city, o.order_id, o.product, o.amount
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id;

-- 2 LEFT JOIN: all customers, 5 rows, Kiran NULL
SELECT c.customer_name, c.city, o.order_id, o.product, o.amount
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id;

-- 3 RIGHT JOIN: all orders, 5 rows, order 105 NULL customer
-- SQLite workaround: swap tables with LEFT JOIN
SELECT c.customer_name, o.order_id, o.product, o.amount
FROM orders o LEFT JOIN customers c ON c.customer_id = o.customer_id;
-- Standard: FROM customers c RIGHT JOIN orders o ON c.customer_id = o.customer_id

-- 4 FULL OUTER JOIN: all both sides, 6 rows, SQLite workaround with UNION
SELECT c.customer_name, o.order_id, o.product, o.amount
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
UNION
SELECT c.customer_name, o.order_id, o.product, o.amount
FROM orders o LEFT JOIN customers c ON c.customer_id = o.customer_id;
-- Standard: FROM customers c FULL OUTER JOIN orders o ON c.customer_id = o.customer_id

-- 5 Duplicates: Asha repeats because 2 orders
SELECT c.customer_name, c.city FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id;

-- Fix with DISTINCT: Asha, Ravi, Meera only once
SELECT DISTINCT c.customer_name, c.city FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id;

-- 6 Self-join: employee and manager, aliases e and m
SELECT e.emp_name AS employee, m.emp_name AS manager
FROM employees e LEFT JOIN employees m ON e.manager_id = m.emp_id;