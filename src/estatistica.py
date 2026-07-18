import pandas as pd

from itertools import combinations
from scipy.stats import ttest_ind


def comparar_grupos(dataset: pd.DataFrame) -> pd.DataFrame:
    """
    Compara o lucro diário entre os grupos do experimento
    utilizando o teste t de Welch.

    Args:
        dataset (pd.DataFrame): Dataset tratado.

    Returns:
        pd.DataFrame: Resultado das comparações entre grupos.
    """

    grupos = dataset["Grupos de usuários"].unique()

    resultados = []

    for grupo_a, grupo_b in combinations(grupos, 2):

        lucro_grupo_a = dataset[
            dataset["Grupos de usuários"] == grupo_a
        ]["lucro"]

        lucro_grupo_b = dataset[
            dataset["Grupos de usuários"] == grupo_b
        ]["lucro"]

        resultado_teste = ttest_ind(
            lucro_grupo_a,
            lucro_grupo_b,
            equal_var=False
        )

        resultados.append(
            {
                "grupo_a": grupo_a,
                "grupo_b": grupo_b,
                "estatistica_t": resultado_teste.statistic,
                "p_valor": resultado_teste.pvalue,
                "significativo": resultado_teste.pvalue < 0.05
            }
        )

    return pd.DataFrame(resultados)