-- Total Revenue per Region
SELECT region, SUM(total_sales) AS total_revenue
FROM sales_table
GROUP BY region
ORDER BY total_revenue DESC;

-- Total Revenue per Product
SELECT product, SUM(total_sales) AS total_revenue
FROM sales_table
GROUP BY product
ORDER BY total_revenue DESC;

-- Monthly Revenue Trend
SELECT DATE_TRUNC('month', order_date) AS month, SUM(total_sales) AS revenue
FROM sales_table
GROUP BY month
ORDER BY month;

-- Top 5 Customers by Revenue
SELECT customer_id, SUM(total_sales) AS total_revenue
FROM sales_table
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 5;

-- Channel-wise Revenue Share
SELECT channel, SUM(total_sales) AS total_revenue
FROM sales_table
GROUP BY channel;