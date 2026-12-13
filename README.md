# Análise de E-commerce Olist

Análise exploratória do e-commerce brasileiro Olist com **SQL (DuckDB)**, **Python (pandas, matplotlib)** e **Data Studio**, com foco em desempenho de vendas e satisfação dos clientes.

**Pergunta-guia:** como está o desempenho do e-commerce e o que afeta a satisfação dos clientes?

**[Ver dashboard interativo](https://datastudio.google.com/s/kVwNhEZk1Eg)**

![Dashboard](dashboard_.png)

## Principais resultados

- **Pedidos atrasados têm nota 2,27, contra 4,29 no prazo.** Cerca de 6,7% dos pedidos atrasam, e a nota cai conforme o atraso cresce.
- **SP concentra 64,4% do faturamento**, e os 5 maiores estados somam 91,9%.
- **Nenhuma categoria passa de 9,3% do faturamento**; as 10 maiores somam 62,4%.
- **O pico de vendas foi em nov/2017** (R$ 987 mil), possivelmente por efeito da Black Friday.

## Dados

- Fonte: [Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- 9 tabelas, cerca de 99 mil pedidos entre set/2016 e out/2018
- Os dados não estão neste repositório. Para reproduzir, baixe-os no Kaggle e coloque os CSVs na pasta `data/`.

## Stack

- Python 3.12
- DuckDB (SQL sobre os CSVs)
- pandas e matplotlib
- Jupyter Notebook (VS Code)
- Looker Studio / Data Studio (dashboard)

## Estrutura do projeto

## Estrutura do projeto

```
olist-analise-ecommerce/
├── data/                    # CSVs do Kaggle (não versionados)
├── dashboard_data/          # tabelas agregadas usadas no dashboard
├── notebooks/
│   └── 01_exploracao.ipynb
├── carregar_dados.py        # carrega os CSVs no DuckDB
├── diagrama_tabelas.png
├── faturamento_mensal.png
├── top_categorias.png
├── atraso_nota.png
├── vendedores_estado.png
├── dashboard.png
└── requirements.txt
```

## Como reproduzir

```bash
git clone https://github.com/caiogabilan/olist-analise-ecommerce.git
cd olist-analise-ecommerce
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
# coloque os CSVs do Kaggle em data/
python carregar_dados.py
```

Depois, abra `notebooks/01_exploracao.ipynb`.

## Visão geral do dataset

- 99.441 pedidos, 96.096 clientes únicos e 3.095 vendedores
- Período: 04/09/2016 a 17/10/2018
- Cerca de 97% dos pedidos foram entregues; cancelados e indisponíveis somam aproximadamente 1,2%
- A recompra é baixa: há só ~3% mais pedidos do que clientes únicos

## Modelo de dados

![Diagrama das tabelas](diagrama_tabelas.png)

`orders` é a tabela central: liga com `customers`, `order_items`, `order_payments` e `order_reviews`. Os itens do pedido (`order_items`) ligam com `products` e `sellers`, e os nomes de categoria são traduzidos pela tabela `product_category_name_translation`. A tabela `geolocation` não foi usada nas análises.

## Análises e resultados

### 1. Como evoluíram pedidos e faturamento por mês?

![Faturamento mensal](faturamento_mensal.png)

- Os pedidos entregues cresceram de forma consistente em 2017, de 750 em jan/2017 para 4.478 em out/2017.
- O pico foi em nov/2017: 7.289 pedidos e R$ 987 mil, possivelmente por efeito da Black Friday.
- Em 2018 o volume se estabiliza entre 6 mil e 7 mil pedidos por mês, com faturamento entre R$ 826 mil e R$ 977 mil.
- _Metodologia:_ considera apenas pedidos entregues e o preço dos itens, sem frete. Os meses de 2016 têm volume muito baixo e ficaram fora da análise de tendência.

### 2. Quais categorias de produto mais vendem?

![Top 10 categorias](top_categorias.png)

- As líderes em faturamento são health_beauty (R$ 1,23 mi), watches_gifts (R$ 1,17 mi) e bed_bath_table (R$ 1,02 mi).
- As 10 maiores categorias concentram 62,4% do faturamento, e nenhuma passa de 9,3%: o negócio é diversificado.
- Volume e faturamento divergem: bed_bath_table lidera em pedidos, mas watches_gifts fatura mais com menos pedidos, porque combina ticket alto (R$ 199 por item) com volume grande. Categorias como musical_instruments (R$ 283) e small_appliances (R$ 278) têm itens ainda mais caros, mas vendem pouco.
- _Metodologia:_ apenas pedidos entregues, preço dos itens sem frete.

### 3. O atraso na entrega afeta a nota de avaliação?

![Nota por faixa de atraso](atraso_nota.png)

- Pedidos entregues no prazo têm nota média de 4,29, contra 2,27 dos atrasados.
- A nota cai conforme o atraso cresce: 3,29 (1 a 3 dias), 2,11 (4 a 7 dias) e 1,70 (mais de 7 dias).
- Cerca de 6,7% dos pedidos entregues chegaram atrasados. Mesmo sendo minoria, um atraso de apenas 1 a 3 dias já reduz a nota em cerca de 1 ponto.
- _Metodologia:_ pedidos entregues com avaliação; nota média por pedido para evitar duplicidade; entrega no dia estimado considerada no prazo. Os dados mostram associação, não causalidade.

### 4. Quais são os maiores vendedores por estado?

![Faturamento por estado do vendedor](vendedores_estado.png)

- SP concentra 64,4% do faturamento (R$ 8,51 mi), mais de 6 vezes o segundo colocado (PR, 9,3%, R$ 1,23 mi). Os 5 maiores estados somam 91,9%.
- Nos grandes estados a venda é pulverizada: os 3 maiores vendedores de SP representam só 7,2% do estado.
- Em estados com poucos vendedores ativos, como BA e PE, os 3 maiores concentram cerca de 90% do faturamento.
- Implicação de negócio: expandir a base de vendedores fora do Sul/Sudeste reduziria a dependência de poucos nomes.
- _Metodologia:_ apenas pedidos entregues, preço dos itens sem frete, ranking com `ROW_NUMBER() OVER (PARTITION BY estado ...)`.

## Autor

**Caio Gabilan**: [LinkedIn](https://www.linkedin.com/in/caiogabilan/) | [GitHub](https://github.com/caiogabilan)
