SELECT t1.product_id,
       t1.product_name,
       sum(t2.quantity) AS total_vendido

FROM products AS t1

JOIN order_items AS t2
ON t1.product_id = t2.product_id

JOIN orders AS t3
ON t2.order_id = t3.order_id

WHERE t3.order_status = 4

GROUP BY t1.product_id, t1.product_name
ORDER BY total_vendido DESC
LIMIT 5