from src.leitura import carregar_dataset
from src.validacao import converter_moeda, converter_data
from src.metricas import adicionar_metricas
from src.estatistica import comparar_grupos


dataset = carregar_dataset(
    "datasets/dataset_02_parceiroB.csv"
)

dataset = converter_moeda(dataset)

dataset = converter_data(dataset)

dataset = adicionar_metricas(dataset)


resultado = comparar_grupos(dataset)


print(resultado)