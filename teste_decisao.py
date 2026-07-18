from src.leitura import carregar_dataset
from src.validacao import converter_moeda, converter_data
from src.metricas import (
    adicionar_metricas,
    calcular_metricas_grupo
)
from src.estatistica import comparar_grupos
from src.decisao import tomar_decisao


dataset = carregar_dataset(
    "datasets/dataset_02_parceiroB.csv"
)

dataset = converter_moeda(dataset)

dataset = converter_data(dataset)

dataset = adicionar_metricas(dataset)

metricas = calcular_metricas_grupo(dataset)

estatistica = comparar_grupos(dataset)

decisao = tomar_decisao(
    metricas,
    estatistica
)

print("Resultado da decisão:")
print(decisao)