from src.leitura import carregar_dataset
from src.validacao import converter_moeda, converter_data
from src.metricas import calcular_metricas_grupo


dataset = carregar_dataset(
    "datasets/dataset_02_parceiroB.csv"
)


dataset = converter_moeda(dataset)
dataset = converter_data(dataset)


resultado = calcular_metricas_grupo(dataset)


print(resultado.to_string())