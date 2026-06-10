SELECT t1.store_id,
       t1.store_name,
       ROUND(sum((t3.quantity * t3.list_price * (1 - t3.discount))), 2) AS total_venda

FROM stores AS t1

JOIN orders AS t2
ON t1.store_id = t2.store_id


JOIN order_items AS t3
ON t2.order_id = t3.order_id

WHERE t2.order_status = 4

GROUP BY t1.store_id, t1.store_name
ORDER BY total_venda DESC