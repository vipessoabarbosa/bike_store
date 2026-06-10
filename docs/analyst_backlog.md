# 🚲 Bike Store - Analytics Backlog

Bem-vindo à equipe de Dados da **Bike Store**! Como seu gestor, preparei este backlog para guiar seus primeiros passos na empresa.

Atualmente, nossa diretoria toma decisões baseadas no "feeling" e em planilhas soltas. Nosso objetivo de médio prazo é estruturar um **Pipeline de BI completo**: estruturar os dados no SQLite, responder a perguntas críticas de negócio via SQL e construir um Dashboard Executivo no Power BI.

---

## 🗺️ Roadmap de Desenvolvimento do Analista

```mermaid
graph TD
    F1[Fase 1: Ingestão e Modelagem SQLite] --> F2[Fase 2: Consultas Operacionais Básicas]
    F2 --> F3[Fase 3: KPIs e Regras de Negócio Avançadas]
    F3 --> F4[Fase 4: Nivelamento de SQL Avançado]
    F4 --> F5[Fase 5: Modelagem Dimensional - Views SQLite]
    F5 --> F6[Fase 6: Dashboard no Power BI]
```

---

## 📋 Sprint 1: Onboarding e Primeiras Demandas (Básicas) — [CONCLUÍDA ✅]

> [!NOTE]
> Parabéns pela entrega! A diretoria recebeu os primeiros números operacionais e o banco de dados está robusto e centralizado.

### [x] 🛠️ Tarefa 1.1: Criação do Banco de Dados SQLite (Técnica)
* **Status:** Concluída com sucesso via script de ingestão automática (`load_data.py`).

### [x] 🔍 Tarefa 1.2: Reconhecimento do Terreno (SQL Básico + Negócio)
* **Status:** Concluída. As 4 queries básicas foram validadas e responderam de forma precisa aos diretores.

---

## 📋 Sprint 2: Cruzamento de Dados e Métricas de Varejo (JOINs & Agregações) — [CONCLUÍDA ✅]

> [!IMPORTANT]
> Agora que os dados estão estruturados, a diretoria quer respostas mais profundas para entender a saúde financeira e operacional da **Bike Store**. Você precisará cruzar múltiplas tabelas usando `INNER JOIN` e realizar agrupamentos (`GROUP BY`).

### 📊 Tarefa 2.1: Faturamento Total por Loja (Visão Financeira)
* **Objetivo de Negócio:** O CEO quer saber qual das nossas 3 lojas está faturando mais para decidir onde investir na próxima campanha de expansão.
* **Sua Tarefa (SQL):** Calcule o faturamento total acumulado para cada loja física.
* **Regra de Negócio:** O faturamento de um item é dado por: `quantidade * preco_tabela * (1 - desconto)`.
* **Tabelas para cruzar:** `orders`, `order_items`, `stores`.
* **Campos no resultado:** Nome da loja (`store_name`) e faturamento total (formatado e ordenado do maior faturamento para o menor).

### 🏆 Tarefa 2.2: Top 5 Produtos Mais Vendidos (Visão de Portfólio)
* **Objetivo de Negócio:** O gerente de compras quer negociar descontos em lote com os fornecedores e precisa saber quais são os nossos 5 modelos de bicicleta mais populares (em quantidade física vendida).
* **Sua Tarefa (SQL):** Liste as 5 bicicletas mais vendidas em toda a história da rede.
* **Tabelas para cruzar:** `order_items`, `products`.
* **Campos no resultado:** Nome da bicicleta (`product_name`), quantidade total vendida (ordenado de forma decrescente, limitado aos 5 primeiros).

### 👥 Tarefa 2.3: Ranking e Comissão dos Vendedores (Visão de Equipe)
* **Objetivo de Negócio:** O Diretor Comercial precisa pagar a comissão mensal da equipe de vendas. Ele precisa de um ranking que mostre quanto cada vendedor faturou.
* **Sua Tarefa (SQL):** Calcule o faturamento total gerado por cada funcionário (`staff`).
* **Tabelas para cruzar:** `orders`, `order_items`, `staffs`.
* **Campos no resultado:** Nome completo do vendedor (concatenado), e-mail e faturamento total gerado (ordenado do maior vendedor para o menor).

### 🚨 Tarefa 2.4: Alerta de Ruptura de Estoque (Visão de Inventário)
* **Objetivo de Negócio:** O coordenador de logística quer evitar perder vendas por falta de produto. Ele precisa de um relatório urgente mostrando quais produtos estão com **estoque crítico** (menos de 5 unidades) em qualquer uma de nossas lojas.
* **Sua Tarefa (SQL):** Liste os produtos que possuem estoque menor que 5 unidades, indicando em qual loja isso está ocorrendo.
* **Tabelas para cruzar:** `stocks`, `stores`, `products`.
* **Campos no resultado:** Nome da loja (`store_name`), nome do produto (`product_name`) e quantidade em estoque (`quantity`), filtrando apenas onde a quantidade é menor que 5.

---

## 📋 Sprint 3: KPIs e Regras de Negócio Avançadas (Métricas e Inteligência) — [CONCLUÍDA ✅]

> [!IMPORTANT]
> Excelente trabalho nas primeiras sprints! Agora a diretoria quer usar os dados de forma estratégica para gerar inteligência competitiva e tomadas de decisão cruciais de mercado. Você precisará aplicar conceitos avançados de agrupamento, filtros de agregados (`HAVING`), funções temporais e cálculos de média de tempo.

### 📈 Tarefa 3.1: Análise de Sazonalidade (Faturamento por Mês/Ano)
* **Objetivo de Negócio:** A diretoria precisa entender quais são os meses de pico de vendas e quais são os períodos fracos de faturamento histórico para planejar campanhas promocionais e prever fluxo de caixa.
* **Sua Tarefa (SQL):** Calcule o faturamento mensal total acumulado histórico (ordenado cronologicamente).
* **Regra de Negócio:** Filtrar pedidos concluídos (`order_status = 4`) e extrair o mês/ano do pedido no formato `YYYY-MM`.
* **Dica SQLite:** Use a função `strftime('%Y-%m', order_date)` para obter o período no agrupamento.
* **Campos no resultado:** Período (`ano_mes`) e faturamento total (formatado em duas casas decimais e ordenado de forma cronológica ascendente).

### 🚚 Tarefa 3.2: Eficiência Logística (Lead Time Médio por Loja)
* **Objetivo de Negócio:** O Diretor de Operações quer saber qual loja física demora mais para enviar os produtos a partir da data de criação do pedido. Lojas muito lentas geram insatisfação.
* **Sua Tarefa (SQL):** Calcule a média de dias que cada loja demora para enviar um pedido (diferença entre a data de envio e a data do pedido).
* **Regra de Negócio:** Filtrar apenas pedidos que possuem data de envio válida (onde `shipped_date IS NOT NULL` e `order_status = 4`), e arredondar a média em duas casas decimais.
* **Dica SQLite:** A diferença de dias pode ser calculada usando `julianday(shipped_date) - julianday(order_date)`.
* **Campos no resultado:** Nome da loja (`store_name`) e tempo médio de envio em dias (`tempo_medio_envio_dias`), ordenado da loja mais rápida para a mais lenta.

### 🏷️ Tarefa 3.3: Penetração e Receita por Categoria de Bicicleta
* **Objetivo de Negócio:** A equipe de marketing quer criar campanhas específicas. Eles precisam saber quais categorias de produtos geram a maior fatia do nosso faturamento.
* **Sua Tarefa (SQL):** Calcule o faturamento total acumulado por categoria de produto, incluindo a quantidade total de itens vendidos em cada uma.
* **Regra de Negócio:** Filtrar pedidos concluídos (`order_status = 4`), agrupar por categoria e ordenar do maior faturamento para o menor.
* **Tabelas para cruzar:** `categories`, `products`, `order_items`, `orders`.
* **Campos no resultado:** Nome da categoria (`category_name`), total de itens vendidos (`total_itens_vendidos`) e faturamento total (`total_faturamento`), ordenado do maior faturamento para o menor.

### 👥 Tarefa 3.4: Clientes Super VIPs (Fidelização de Clientes)
* **Objetivo de Negócio:** Criar um programa de fidelidade piloto. Precisamos identificar quem são os clientes "Super VIPs" que já compraram **3 ou mais vezes** conosco na história da rede.
* **Sua Tarefa (SQL):** Liste os clientes que realizaram 3 ou mais pedidos distintos, exibindo o nome completo do cliente, o e-mail, a quantidade de pedidos feitos e o valor total já gasto por eles.
* **Regra de Negócio:** Filtrar apenas pedidos concluídos (`order_status = 4`) e utilizar a cláusula `HAVING` para limitar a clientes com 3 ou mais pedidos distintos (`COUNT(DISTINCT order_id) >= 3`).
* **Campos no resultado:** Nome completo (`nome_cliente`), e-mail (`email`), quantidade de pedidos feitos (`total_pedidos`) e valor total gasto (`total_gasto`), ordenado pelo valor gasto de forma decrescente.

---

## 📋 Sprint 4: Nivelamento de SQL Avançado (Novos Comandos) — [ATIVA 🚀]

> [!IMPORTANT]
> Esta sprint é focada na consolidação de comandos avançados no SQLite que ainda não foram utilizados no projeto. Nosso objetivo é dominar o uso de CTEs, LEFT JOINs, Window Functions e instruções DDL/DML aplicadas a desafios de negócio reais.

### 🚲 Tarefa 4.1: CTE & LEFT JOIN (Produtos Nunca Vendidos)
* **Objetivo de Negócio:** O gerente de compras deseja identificar quais bicicletas do nosso catálogo nunca tiveram nenhuma venda registrada para avaliar a descontinuação delas ou fazer promoções.
* **Sua Tarefa (SQL):** Crie uma `CTE` selecionando os dados dos produtos e realize um `LEFT JOIN` com a tabela `order_items`, filtrando para retornar apenas as linhas onde o código do pedido (`order_id`) for nulo.
* **Campos no resultado:** ID do produto (`product_id`), nome do produto (`product_name`) e o preço de tabela (`list_price`), ordenado pelo ID do produto.
* **Arquivo para salvar:** `task/task_4.1.sql`

### 📈 Tarefa 4.2: Window Function - Running Total (Faturamento Acumulado)
* **Objetivo de Negócio:** O Diretor Financeiro precisa ver o crescimento histórico acumulado mês a mês (fluxo contínuo) para analisar a saúde de caixa da rede.
* **Sua Tarefa (SQL):** Calcule o faturamento mensal histórico de pedidos concluídos (`order_status = 4`) e adicione uma coluna de faturamento acumulado usando a função de janela `SUM() OVER (ORDER BY ...)`.
* **Campos no resultado:** Período (`ano_mes`), faturamento mensal e faturamento acumulado (ambos formatados com 2 casas decimais).
* **Arquivo para salvar:** `task/task_4.2.sql`

### 📉 Tarefa 4.3: Window Function - LAG (Crescimento Month-over-Month)
* **Objetivo de Negócio:** O Diretor Comercial precisa de uma análise comparativa mensal para entender a variação percentual de vendas de um mês em relação ao anterior.
* **Sua Tarefa (SQL):** Calcule o faturamento mensal e use a função `LAG()` para trazer o faturamento do mês anterior na mesma linha, calculando a taxa de variação percentual.
* **Campos no resultado:** Período (`ano_mes`), faturamento do mês atual, faturamento do mês anterior e taxa de variação percentual (`var_percentual`), ordenada cronologicamente.
* **Arquivo para salvar:** `task/task_4.3.sql`

### 🏆 Tarefa 4.4: Window Function - ROW_NUMBER & PARTITION BY (Top 3 Bicicletas por Categoria)
* **Objetivo de Negócio:** O gerente de estoque quer promover em destaque no site os 3 produtos mais caros de cada categoria de bicicleta.
* **Sua Tarefa (SQL):** Use `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` para numerar e filtrar as 3 bicicletas de maior valor em cada categoria.
* **Campos no resultado:** Nome da categoria, nome do produto, preço de tabela (`list_price`) e a posição no ranking da categoria (filtrado para retornar apenas posições de 1 a 3).
* **Arquivo para salvar:** `task/task_4.4.sql`

### 📇 Tarefa 4.5: UNION ALL (Lista Unificada de Contatos)
* **Objetivo de Negócio:** A equipe de suporte de TI precisa de uma base de e-mails unificada de todos os envolvidos na empresa (Clientes e Funcionários ativos) para disparar avisos de segurança.
* **Sua Tarefa (SQL):** Una os nomes e e-mails de clientes com os nomes e e-mails de funcionários ativos (`active = 1`) usando a cláusula `UNION ALL`. Adicione uma coluna identificadora `tipo_usuario` ('Cliente' ou 'Funcionário').
* **Campos no resultado:** Nome completo, e-mail e tipo de usuário (ordenado alfabeticamente pelo nome).
* **Arquivo para salvar:** `task/task_4.5.sql`

### 🛠️ Tarefa 4.6: DDL & DML Prático (Simulação de Aumento Temporário)
* **Objetivo de Negócio:** A diretoria solicitou um estudo prático de reajuste de preço de 10% apenas para produtos da marca "Electra". Para isso, faremos uma simulação isolada em banco criando uma tabela temporária de simulação.
* **Sua Tarefa (SQL):** Desenvolva uma query contendo as seguintes ações sequenciais comentadas:
  1. **DDL:** Crie uma tabela chamada `promocao_temp` (`product_id INT`, `product_name TEXT`, `list_price REAL`).
  2. **DML:** Copie os dados da tabela `products` para a tabela `promocao_temp` trazendo apenas os produtos que pertencem à marca "Electra" (`brand_id` correspondente).
  3. **DML:** Atualize o preço (`list_price`) de todos os itens da tabela `promocao_temp` aplicando um aumento de 10% (`list_price * 1.10`).
  4. **DML:** delete da tabela `promocao_temp` os produtos cujo novo preço ajustado seja maior que $2000.00 (para manter o teto comercial).
  5. **DDL:** Remova a tabela `promocao_temp` com o comando `DROP TABLE`.
* **Arquivo para salvar:** `task/task_4.6.sql`

---

## 📋 Sprint 5: Modelagem Dimensional & Regras de Negócio para Power BI — [AGUARDANDO ⏳]

> [!IMPORTANT]
> Chegamos à fase de Engenharia de Dados para BI! O objetivo desta sprint é estruturar e salvar **Views** (Tabelas Virtuais) no SQLite contendo as dimensões de contexto e a tabela fato centralizada de vendas.

* **Tarefa 5.1:** View de Clientes (`dim_customers`)
* **Tarefa 5.2:** View de Catálogo de Produtos (`dim_products`)
* **Tarefa 5.3:** View de Funcionários e Lojas (`dim_staffs`)
* **Tarefa 5.4:** View Fato de Vendas (`fact_sales`)

---

## 📋 Sprint 6: Desenvolvimento de Dashboards no Power BI — [AGUARDANDO ⏳]

> [!IMPORTANT]
> O objetivo desta etapa é conectar o Power BI ao banco de dados SQLite, desenhar o modelo de dados dimensional e criar análises interativas e cálculos dinâmicos de negócio.

* **Conexão & Modelo:** Importação das VIEWs de dimensões e fato criadas no Sprint 5, estabelecendo os relacionamentos 1:N.
* **Medidas DAX:** Criação de fórmulas DAX dinâmicas para calcular Ticket Médio Dinâmico, taxa de Churn, Recorrência de clientes e LTV.
* **Design do Painel:** Construção de um painel interativo premium com KPIs e filtros para auxiliar na tomada de decisão dos diretores.

---

## 🚀 Como entregar suas tarefas?
1. Desenvolva as consultas SQL respondendo a cada uma das tarefas propostas na Sprint 4.
2. Salve os arquivos SQL correspondentes dentro de uma pasta chamada `task/` (ex: `task_4.1.sql`, `task_4.2.sql`...) para manter a organização das sprints anteriores.
3. Responda diretamente a mim com os relatórios e códigos criados!
