SELECT count(product_id) AS qtd_produto,
       ROUND(avg(list_price),2) AS preco_medio

FROM products