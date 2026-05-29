# Mapa de Ligações das Tabelas (Modelo Bike Store)

Este documento contém o mapa de ligações (Modelo Entidade-Relacionamento) para o banco de dados da **Bike Store**, baseado nos arquivos `.csv` presentes no projeto. 

---

## 1. Diagrama de Entidade-Relacionamento (ERD)

Abaixo está a representação visual de como as tabelas se conectam entre si. As chaves primárias estão marcadas com **PK** e as chaves estrangeiras com **FK**.

```mermaid
erDiagram
    BRANDS {
        int brand_id PK
        varchar brand_name
    }
    CATEGORIES {
        int category_id PK
        varchar category_name
    }
    PRODUCTS {
        int product_id PK
        varchar product_name
        int brand_id FK
        int category_id FK
        int model_year
        decimal list_price
    }
    STOCKS {
        int store_id PK_FK
        int product_id PK_FK
        int quantity
    }
    STORES {
        int store_id PK
        varchar store_name
        varchar phone
        varchar email
        varchar street
        varchar city
        varchar state
        varchar zip_code
    }
    STAFFS {
        int staff_id PK
        varchar first_name
        varchar last_name
        varchar email
        varchar phone
        int active
        int store_id FK
        int manager_id FK
    }
    CUSTOMERS {
        int customer_id PK
        varchar first_name
        varchar last_name
        varchar phone
        varchar email
        varchar street
        varchar city
        varchar state
        varchar zip_code
    }
    ORDERS {
        int order_id PK
        int customer_id FK
        int order_status
        date order_date
        date required_date
        date shipped_date
        int store_id FK
        int staff_id FK
    }
    ORDER_ITEMS {
        int order_id PK_FK
        int item_id PK
        int product_id FK
        int quantity
        decimal list_price
        decimal discount
    }

    BRANDS ||--o{ PRODUCTS : "brand_id"
    CATEGORIES ||--o{ PRODUCTS : "category_id"
    PRODUCTS ||--o{ ORDER_ITEMS : "product_id"
    PRODUCTS ||--o{ STOCKS : "product_id"
    STORES ||--o{ STOCKS : "store_id"
    STORES ||--o{ STAFFS : "store_id"
    STORES ||--o{ ORDERS : "store_id"
    CUSTOMERS ||--o{ ORDERS : "customer_id"
    STAFFS ||--o{ ORDERS : "staff_id"
    STAFFS ||--o{ STAFFS : "manager_id (auto-relacionamento)"
    ORDERS ||--o{ ORDER_ITEMS : "order_id"
```

---

## 2. Detalhamento Técnico das Ligações

As conexões acima ocorrem por meio de chaves que vinculam uma tabela à outra. Veja abaixo a lista exata dessas pontes de integração:

### A. Catálogo e Produtos (`products.csv`)
* **Ligação 1:** `products.brand_id` -> `brands.brand_id`
  * *Explicação:* Cada produto pertence a exatamente **uma** marca. Uma marca pode ter vários produtos cadastrados.
* **Ligação 2:** `products.category_id` -> `categories.category_id`
  * *Explicação:* Cada produto pertence a exatamente **uma** categoria. Uma categoria pode agrupar vários produtos.

### B. Gestão de Estoques (`stocks.csv`)
* **Ligação 1:** `stocks.store_id` -> `stores.store_id`
  * *Explicação:* O estoque é controlado por loja física.
* **Ligação 2:** `stocks.product_id` -> `products.product_id`
  * *Explicação:* Identifica qual produto está armazenado em qual quantidade.
  * *Nota:* A combinação de (`store_id`, `product_id`) forma uma **Chave Primária Composta** nesta tabela.

### C. Equipe e Lojas (`staffs.csv`)
* **Ligação 1:** `staffs.store_id` -> `stores.store_id`
  * *Explicação:* Cada funcionário está alocado e trabalha em uma loja física específica.
* **Ligação 2 (Auto-relacionamento):** `staffs.manager_id` -> `staffs.staff_id`
  * *Explicação:* Define a hierarquia interna. O campo `manager_id` de um funcionário aponta para o `staff_id` do seu gerente direto.

### D. Vendas e Pedidos (`orders.csv`)
* **Ligação 1:** `orders.customer_id` -> `customers.customer_id`
  * *Explicação:* Vincula a venda ao cliente que realizou a compra.
* **Ligação 2:** `orders.store_id` -> `stores.store_id`
  * *Explicação:* Identifica em qual loja física a compra foi faturada.
* **Ligação 3:** `orders.staff_id` -> `staffs.staff_id`
  * *Explicação:* Identifica qual vendedor registrou e realizou a venda.

### E. Itens da Venda (`order_items.csv`)
* **Ligação 1:** `order_items.order_id` -> `orders.order_id`
  * *Explicação:* Vincula o item ao pedido geral de venda.
* **Ligação 2:** `order_items.product_id` -> `products.product_id`
  * *Explicação:* Identifica qual produto específico foi adquirido naquela linha do pedido.
  * *Nota:* A combinação de (`order_id`, `item_id`) forma a **Chave Primária Composta** desta tabela.

---

## 3. Exemplos de Consultas Úteis (JOINs)

Caso precise cruzar esses arquivos no futuro usando **SQL** ou bibliotecas de análise de dados (como o **Pandas** no Python), aqui estão as lógicas de conexão mais comuns:

### Saber o Nome do Produto e sua Categoria/Marca:
* **SQL:**
  ```sql
  SELECT p.product_name, c.category_name, b.brand_name
  FROM products p
  INNER JOIN categories c ON p.category_id = c.category_id
  INNER JOIN brands b ON p.brand_id = b.brand_id;
  ```

### Ver os Itens de um Pedido com Detalhes do Produto e Preço Pago:
* **SQL:**
  ```sql
  SELECT oi.order_id, p.product_name, oi.quantity, oi.list_price, oi.discount
  FROM order_items oi
  INNER JOIN products p ON oi.product_id = p.product_id;
  ```

### Saber Qual Loja e Qual Vendedor Fizeram um Determinado Pedido:
* **SQL:**
  ```sql
  SELECT o.order_id, s.store_name, st.first_name AS staff_name, c.first_name AS customer_name
  FROM orders o
  INNER JOIN stores s ON o.store_id = s.store_id
  INNER JOIN staffs st ON o.staff_id = st.staff_id
  INNER JOIN customers c ON o.customer_id = c.customer_id;
  ```
