SELECT count(order_id) AS total_pedidos,
       order_status AS codigo_status,
       CASE 
        WHEN order_status = 1 THEN 'Pendente'
        WHEN order_status = 2 THEN 'Em processamento'
        WHEN order_status = 3 THEN 'Rejeitado'
        WHEN order_status = 4 THEN 'Concluído' 
        ELSE 'Não identificado' 
       END AS descricao_status

FROM orders

GROUP BY codigo_status
