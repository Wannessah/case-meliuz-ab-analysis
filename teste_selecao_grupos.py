from src.leitura import carregar_dataset
from src.validacao import converter_moeda, converter_data
from src.metricas import adicionar_metricas


dataset = carregar_dataset(
    "datasets/dataset_02_parceiroB.csv"
)

dataset = converter_moeda(dataset)
dataset = converter_data(dataset)
dataset = adicionar_metricas(dataset)


grupos = dataset["Grupos de usuários"].unique()

print("Grupos encontrados:")
print(grupos)


grupo_a = grupos[0]
grupo_b = grupos[1]


lucro_grupo_a = dataset[
    dataset["Grupos de usuários"] == grupo_a
]["lucro"]


lucro_grupo_b = dataset[
    dataset["Grupos de usuários"] == grupo_b
]["lucro"]


print("\nGrupo A:", grupo_a)
print(lucro_grupo_a.head())


print("\nGrupo B:", grupo_b)
print(lucro_grupo_b.head())