SELECT 
       (strftime('%Y-%m', order_date)) AS AnoMes,
       ROUND(sum((t2.quantity * t2.list_price * (1 - t2.discount))), 2) AS total_venda

FROM orders AS t1

INNER JOIN order_items AS t2
ON t1.order_id = t2.order_id

WHERE t1.order_status = '4'
GROUP BY AnoMes
ORDER BY AnoMes