from src.leitura import carregar_dataset
from src.validacao import (
    validar_colunas,
    verificar_nulos,
    converter_moeda,
    converter_data
)


dataset = carregar_dataset(
    "datasets/dataset_02_parceiroB.csv"
)


dataset_limpo = converter_moeda(dataset)
dataset_limpo = converter_data(dataset_limpo)


print(dataset_limpo.head())


print("\nTipos:")
print(dataset_limpo.dtypes)