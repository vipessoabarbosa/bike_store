SELECT t1.staff_id,
       first_name || ' ' || last_name AS nome_completo,
       email,
       ROUND(sum((t3.quantity * t3.list_price * (1 - t3.discount))), 2) AS total_venda


FROM staffs AS t1

INNER JOIN orders AS t2
on t1.staff_id = t2.staff_id

INNER JOIN order_items AS t3
on t2.order_id = t3.order_id

WHERE t2.order_status = 4

GROUP BY t1.staff_id, t1.first_name, t1.last_name, t1.email

ORDER BY total_venda DESC