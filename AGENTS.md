# Instruções para o Agente

## Antes de modificar qualquer arquivo

1. Leia o `CLAUDE.md`.
2. Entenda o objetivo do projeto.
3. Verifique a estrutura atual do código.
4. Identifique quais arquivos realmente precisam ser alterados.

---

## Princípios de desenvolvimento

O projeto deve permanecer:

- simples;
- organizado;
- fácil de entender;
- adequado para uma pessoa iniciante em Python;
- sem complexidade desnecessária.

Não adicionar bibliotecas ou funcionalidades sem necessidade.

---

## Responsabilidades do Python

O Python deve ser responsável por:

- ler os arquivos CSV;
- validar os dados;
- tratar os dados;
- calcular as métricas;
- realizar os testes estatísticos;
- tomar a decisão;
- salvar os resultados.

---

## Responsabilidades da IA

A IA pode:

- interpretar os resultados;
- explicar as métricas;
- explicar os resultados estatísticos;
- gerar análises em linguagem natural;
- produzir um relatório executivo.

A IA não deve alterar os valores calculados pelo Python.

---

## Regras de análise

Ao interpretar os resultados:

1. Utilizar os valores presentes no `resumo.json`.
2. Não inventar dados.
3. Não alterar os valores das métricas.
4. Não afirmar que uma diferença é significativa quando o campo `significativo` for `false`.
5. Explicar quando o resultado for inconclusivo.
6. Diferenciar claramente:
   - maior resultado observado;
   - diferença estatisticamente significativa.

---

## Regra para alterações no código

Ao fazer uma alteração:

1. Explicar o que será alterado.
2. Alterar apenas o necessário.
3. Preservar o funcionamento existente.
4. Testar a alteração.
5. Verificar se os três datasets continuam funcionando.

---

## Estilo das respostas

As explicações devem ser:

- claras;
- didáticas;
- objetivas;
- adequadas para uma pessoa iniciante.

Evitar explicações excessivamente complexas quando uma solução simples for suficiente.