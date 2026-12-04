-- Category performance: revenue share, orders, AOV per category.
SELECT p.category,
       COUNT(*)                 AS orders,
       ROUND(SUM(o.revenue), 2) AS revenue,
       ROUND(100.0 * SUM(o.revenue) / (SELECT SUM(revenue) FROM orders), 1)
                                AS revenue_share_pct,
       ROUND(AVG(o.revenue), 2) AS avg_order_value
FROM orders o
JOIN products p ON p.product_id = o.product_id
GROUP BY p.category
ORDER BY revenue DESC;
