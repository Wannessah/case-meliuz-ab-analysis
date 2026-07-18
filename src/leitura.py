import pandas as pd


def carregar_dataset(caminho: str) -> pd.DataFrame:
    """
    Carrega um dataset CSV e retorna um DataFrame.

    Args:
        caminho (str): Caminho do arquivo CSV.

    Returns:
        pd.DataFrame: Dataset carregado.
    """

    return pd.read_csv(caminho)
