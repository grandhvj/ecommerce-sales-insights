-- Headline KPIs for the full year.
SELECT COUNT(*)                          AS orders,
       COUNT(DISTINCT customer_id)       AS buying_customers,
       ROUND(SUM(revenue), 2)            AS total_revenue,
       ROUND(AVG(revenue), 2)            AS avg_order_value,
       SUM(quantity)                     AS units_sold,
       ROUND(AVG(discount_pct) * 100, 2) AS avg_discount_pct
FROM orders;
