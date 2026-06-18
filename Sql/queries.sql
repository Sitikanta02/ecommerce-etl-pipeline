-- Total Records
SELECT COUNT(*) FROM customer_behavior;

-- Revenue by Category
SELECT product_category,
SUM(total_amount) AS revenue
FROM customer_behavior
GROUP BY product_category
ORDER BY revenue DESC;

-- Revenue by City
SELECT city,
SUM(total_amount) AS revenue
FROM customer_behavior
GROUP BY city
ORDER BY revenue DESC;

-- Average Customer Rating
SELECT AVG(customer_rating)
FROM customer_behavior;

-- Returning Customers
SELECT COUNT(*)
FROM customer_behavior
WHERE is_returning_customer = TRUE;

-- Top 10 Orders
SELECT order_id,
customer_id,
total_amount
FROM customer_behavior
ORDER BY total_amount DESC
LIMIT 10;