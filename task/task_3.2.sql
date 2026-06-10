SELECT t1.store_name,
        ROUND(AVG((julianday(t2.shipped_date) - julianday(t2.order_date))), 2) AS Tempo_Medio_Entrega

FROM stores AS t1

INNER JOIN orders AS t2
ON t1.store_id = t2.store_id

WHERE t2.order_status = '4' AND t2.shipped_date IS NOT NULL
GROUP BY t1.store_id, t1.store_name
ORDER BY Tempo_Medio_Entrega ASC
