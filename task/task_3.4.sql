-- FILTRO Order_Status = 4 (Completed)

SELECT t1.customer_id,
       t1.first_name || ' ' || t1.last_name AS nome_completo,
       COUNT(DISTINCT order_id) AS total_pedidos

FROM customers AS t1

INNER JOIN orders AS t2
ON t1.customer_id = t2.customer_id

WHERE t2.order_status = 4

GROUP BY t1.customer_id, t1.first_name
HAVING total_pedidos >= 3
ORDER BY total_pedidos DESC;

-- Sem Filtro WHERE Order_Status = 4 

SELECT t1.customer_id,
       t1.first_name || ' ' || t1.last_name AS nome_completo,
       COUNT(DISTINCT order_id) AS total_pedidos

FROM customers AS t1

INNER JOIN orders AS t2
ON t1.customer_id = t2.customer_id

GROUP BY t1.customer_id, t1.first_name
HAVING total_pedidos >= 3
ORDER BY total_pedidos DESC;