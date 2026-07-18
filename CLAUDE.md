# Projeto: Análise Automatizada de Testes A/B

## Objetivo

Este projeto analisa datasets de testes A/B do Méliuz.

Os datasets contêm dados de diferentes grupos de usuários e parceiros.

O sistema deve:

1. Ler um arquivo CSV.
2. Validar e tratar os dados.
3. Calcular métricas financeiras.
4. Comparar os grupos estatisticamente.
5. Identificar o grupo com melhor desempenho.
6. Tomar uma decisão baseada nos resultados.
7. Salvar um resumo estruturado em JSON.
8. Gerar um relatório analítico.

---

## Regra principal

O Python é responsável pelos cálculos.

A IA não deve:

- inventar valores;
- alterar resultados estatísticos;
- recalcular métricas de forma diferente;
- criar conclusões que contradigam o `resumo.json`.

A IA deve interpretar os resultados já calculados pelo Python.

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
├── prompts/
│   └── Prompts utilizados pelo projeto
│
├── README.md
├── AGENTS.md
├── CLAUDE.md
└── requirements.txt


## Fluxo da aplicação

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
Relatório analítico

---

## Métricas calculadas

O sistema calcula:

- compradores;
- comissão;
- cashback;
- vendas totais;
- lucro;
- margem;
- ticket médio;
- cashback médio.

---

## Fórmulas

Lucro = Comissão - Cashback

Margem = Lucro / Vendas Totais

Ticket Médio = Vendas Totais / Compradores

Cashback Médio = Cashback / Compradores

---

## Decisões possíveis

O sistema pode retornar:

### Escalar

Quando o grupo com maior lucro apresenta diferença estatisticamente significativa em relação aos demais grupos.

### Resultado inconclusivo

Quando o grupo com maior lucro não apresenta diferença estatisticamente significativa em relação a pelo menos um dos grupos comparados.

---

## Como executar

Para executar a análise:

```text
python src/main.py caminho/do/arquivo.csv
```

Exemplo:

```text
python src/main.py datasets/dataset_01_parceiroA.csv
```

---

## Saídas

Para cada dataset analisado, o sistema gera:

```text
outputs/
└── nome_do_dataset/
    ├── resumo.json
    └── relatorio.md
```

O arquivo `resumo.json` é a fonte principal dos resultados calculados.

---

## Regra para alterações

Antes de alterar o código:

1. Entender a estrutura existente.
2. Verificar se a alteração é realmente necessária.
3. Evitar adicionar complexidade desnecessária.
4. Preservar o funcionamento dos três datasets.
5. Não alterar cálculos estatísticos sem justificativa.
6. Manter o projeto simples e adequado ao escopo do case.

