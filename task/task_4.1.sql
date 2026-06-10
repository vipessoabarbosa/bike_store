WITH tb_order_products AS (

    SELECT t1.product_id,
        t1.product_name,
        t1.list_price,
        t2.product_id AS id_vendido

    FROM products AS t1

    LEFT JOIN order_items AS t2
    ON t1.product_id = t2.product_id
)

SELECT product_id,
    product_name,
    list_price

FROM tb_order_products

WHERE id_vendido IS NULL
