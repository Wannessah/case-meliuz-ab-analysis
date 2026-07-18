# Análise Automatizada de Testes A/B

## Sobre o projeto

Este projeto realiza a análise automatizada de testes A/B utilizando dados de diferentes grupos de usuários e parceiros.

A solução foi desenvolvida em Python e tem como objetivo transformar dados brutos em uma recomendação baseada em métricas financeiras e análise estatística.

---

## Objetivo

A partir de um arquivo CSV, o sistema:

1. Carrega os dados;
2. Valida e trata as informações;
3. Calcula métricas financeiras;
4. Agrega os resultados por grupo;
5. Realiza comparações estatísticas;
6. Identifica o grupo com melhor desempenho;
7. Toma uma decisão;
8. Salva os resultados em JSON;
9. Gera um relatório analítico.

---

## Arquitetura da solução

```text
CSV
 ↓
Leitura
 ↓
Validação e tratamento
 ↓
Cálculo de métricas
 ↓
Análise estatística
 ↓
Tomada de decisão
 ↓
resumo.json
 ↓
LLM
 ↓
Análise executiva
```

---

## Métricas calculadas

### Lucro

```text
Lucro = Comissão - Cashback
```

### Margem

```text
Margem = Lucro / Vendas Totais
```

### Ticket médio

```text
Ticket Médio = Vendas Totais / Compradores
```

### Cashback médio

```text
Cashback Médio = Cashback / Compradores
```

---

## Análise estatística

Os grupos são comparados utilizando o teste t de Welch.

As comparações são realizadas entre todos os pares de grupos disponíveis.

Exemplo:

```text
Grupo 1 × Grupo 2
Grupo 1 × Grupo 3
Grupo 2 × Grupo 3
```

Um resultado é considerado estatisticamente significativo quando:

```text
p-valor < 0.05
```

---

## Regra de decisão

### Escalar

O grupo com maior lucro é recomendado para escala quando apresenta diferença estatisticamente significativa em relação aos demais grupos.

### Resultado inconclusivo

O resultado é considerado inconclusivo quando o grupo com maior lucro não apresenta diferença estatisticamente significativa em relação a pelo menos um dos grupos comparados.

---

## Uso da LLM

A LLM é utilizada como uma camada de interpretação dos resultados.

O Python é responsável por:

* cálculos;
* métricas;
* testes estatísticos;
* decisões.

A LLM é responsável por:

* interpretar os resultados;
* explicar os dados;
* contextualizar a decisão;
* gerar uma análise executiva em linguagem natural.

A LLM não deve recalcular ou alterar os resultados gerados pelo Python.

---

## Como executar

Com o ambiente virtual ativado:

```bash
python src/main.py datasets/dataset_01_parceiroA.csv
```

Exemplo:

```bash
python src/main.py datasets/dataset_02_parceiroB.csv
```

---

## Saídas

Após a execução, o sistema gera:

```text
outputs/
└── nome_do_dataset/
    ├── resumo.json
    └── relatorio.md
```

---

## Estrutura do projeto

```text
case-meliuz/
│
├── datasets/
│   └── Arquivos CSV de entrada
│
├── outputs/
│   └── Resultados das análises
│
├── prompts/
│   └── Prompt para análise pela LLM
│
├── src/
│   ├── main.py
│   ├── leitura.py
│   ├── validacao.py
│   ├── metricas.py
│   ├── estatistica.py
│   ├── decisao.py
│   ├── saida.py
│   ├── relatorio.py
│   └── utils.py
│
├── README.md
├── AGENTS.md
├── CLAUDE.md
└── requirements.txt
```

---

## Tecnologias utilizadas

* Python;
* Pandas;
* NumPy;
* SciPy;
* LLM para interpretação dos resultados.

```
```
