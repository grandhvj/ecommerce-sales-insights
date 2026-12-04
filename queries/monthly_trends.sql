-- Monthly trend: orders, revenue, AOV — the seasonality view.
SELECT substr(order_date, 1, 7) AS month,
       COUNT(*)                 AS orders,
       ROUND(SUM(revenue), 2)   AS revenue,
       ROUND(AVG(revenue), 2)   AS avg_order_value
FROM orders
GROUP BY month
ORDER BY month;
