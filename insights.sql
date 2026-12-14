SELECT DATE_FORMAT(ordered_on, '%Y-%m') AS sales_month,
       SUM(quantity * price_inr) AS revenue_inr,
       COUNT(DISTINCT customer) AS buyers
FROM demo_orders WHERE status = 'paid'
GROUP BY sales_month ORDER BY sales_month;

SELECT customer, COUNT(*) AS purchases, SUM(quantity * price_inr) AS spend
FROM demo_orders WHERE status = 'paid'
GROUP BY customer HAVING COUNT(*) > 1 ORDER BY spend DESC;
