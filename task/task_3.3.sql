SELECT t4.category_name,
       SUM(t2.quantity) AS qtd_pedidos,
       ROUND(sum((t2.quantity * t2.list_price * (1 - t2.discount))), 2) AS total_venda

FROM orders AS t1

INNER JOIN order_items AS t2
ON t1.order_id = t2.order_id

INNER JOIN products AS t3
ON t2.product_id = t3.product_id

INNER JOIN categories AS t4
ON t3.category_id = t4.category_id

WHERE t1.order_status = '4'

GROUP BY t4.category_id, t4.category_name
ORDER BY total_venda DESC;