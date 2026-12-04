-- Top 10 products by revenue, with their category.
SELECT p.product_name,
       p.category,
       COUNT(*)               AS orders,
       SUM(o.quantity)        AS units,
       ROUND(SUM(o.revenue), 2) AS revenue
FROM orders o
JOIN products p ON p.product_id = o.product_id
GROUP BY o.product_id
ORDER BY revenue DESC
LIMIT 10;
