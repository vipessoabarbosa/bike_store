SELECT t1.store_name,
       t3.product_name,
       t2.quantity

FROM stores AS t1

INNER JOIN stocks AS t2
ON t1.store_id = t2.store_id

INNER JOIN products as t3
on t2.product_id = t3.product_id

WHERE t2.quantity <= 5