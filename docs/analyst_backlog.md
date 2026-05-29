# 🚲 Bike Store - Analytics Backlog

Bem-vindo à equipe de Dados da **Bike Store**! Como seu gestor, preparei este backlog para guiar seus primeiros passos na empresa.

Atualmente, nossa diretoria toma decisões baseadas no "feeling" e em planilhas soltas. Nosso objetivo de médio prazo é estruturar um **Pipeline de BI completo**: estruturar os dados no SQLite, responder a perguntas críticas de negócio via SQL e construir um Dashboard Executivo no Power BI.

---

## 🗺️ Roadmap de Desenvolvimento do Analista

```mermaid
graph TD
    F1[Fase 1: Ingestão e Modelagem SQLite] --> F2[Fase 2: Consultas Operacionais Básicas]
    F2 --> F3[Fase 3: KPIs e Regras de Negócio Avançadas]
    F3 --> F4[Fase 4: Modelagem Estrela e Power BI]
```

---

## 📋 Sprint 1: Onboarding e Primeiras Demandas (Básicas)

> [!IMPORTANT]
> A diretoria acaba de solicitar um relatório rápido sobre o perfil básico dos nossos clientes e o status das nossas lojas. Como ainda não temos um banco de dados unificado, seu primeiro passo é a estruturação técnica.

### 🛠️ Tarefa 1.1: Criação do Banco de Dados SQLite (Técnica)
* **Objetivo:** Criar um banco de dados chamado `bike_store.db` no SQLite e importar todos os 9 arquivos `.csv` para dentro dele como tabelas.
* **Critérios de Aceitação:**
  - Todas as 9 tabelas criadas com seus nomes originais (ex: `customers`, `orders`, `products`, etc.).
  - Tipagem correta dos dados (IDs como inteiros, preços como decimais/reais, datas como TEXT no formato `YYYY-MM-DD`).
  - *Dica:* Você pode usar ferramentas visuais como o *DB Browser for SQLite* ou scripts em Python para automatizar essa carga de CSVs para SQLite.

### 🔍 Tarefa 1.2: Reconhecimento do Terreno (SQL Básico + Negócio)
Agora que os dados estão no banco de dados, responda a estas 4 perguntas rápidas de negócio usando queries SQL simples:
1. **Quem são nossos clientes de Nova York?** Crie uma query que filtre apenas os clientes (`customers`) que moram no estado de `NY`. Queremos saber o nome completo e o e-mail deles para uma campanha de marketing local.
2. **Quantos produtos temos cadastrados e qual a média de preço?** A diretoria quer entender o tamanho do nosso catálogo. Calcule a quantidade total de produtos (`product_id`) e a média de preço de tabela (`list_price`).
3. **Quais são os status dos pedidos?** Na tabela `orders`, o campo `order_status` é representado por números. Quais números diferentes aparecem nessa coluna? Faça uma query para listar os status únicos.
4. **Quem são os gerentes da equipe?** Analisando a tabela `staffs`, crie uma consulta para listar apenas os funcionários que não possuem gerente (ou seja, onde `manager_id IS NULL`). Esses são os nossos gerentes gerais.

---

## 📈 O que você vai aprender sobre o Negócio nesta Sprint?
* **Localização geográfica dos clientes:** Entender onde está concentrado nosso público-alvo (crucial para logística e marketing).
* **Posicionamento de preço:** Entender a faixa média de preço do nosso catálogo (se vendemos bicicletas premium ou de entrada).
* **Estrutura organizacional:** Entender quem lidera cada loja física da Bike Store.

---

## 🚀 Como entregar suas tarefas?
1. Execute as queries SQL em sua ferramenta SQLite.
2. Anote os resultados encontrados e os respectivos códigos SQL utilizados para chegar a cada resposta.
3. Responda diretamente a mim (seu gestor) com os relatórios solicitados e os scripts SQL.

*Bom trabalho e mãos à obra!*
