import pandas as pd


COLUNAS_OBRIGATORIAS = [
    "Data",
    "Grupos de usuários",
    "Parceiro",
    "compradores",
    "comissão",
    "cashback",
    "vendas totais"
]

def validar_colunas(dataset):
    """
    Verifica se o dataset possui todas as colunas obrigatórias.

    Args:
        dataset (pd.DataFrame): Dados carregados.

    Returns:
        bool: True se todas as colunas existirem, False caso contrário.
    """

    return set(COLUNAS_OBRIGATORIAS).issubset(dataset.columns)

def verificar_nulos(dataset):
    """
    Verifica a quantidade de valores nulos em cada coluna.

    Args:
        dataset (pd.DataFrame): Dados carregados.

    Returns:
        pd.Series: Quantidade de valores nulos por coluna.
    """

    return dataset.isnull().sum()

def converter_moeda(dataset):
    """
    Converte colunas monetárias de texto para número.

    Args:
        dataset (pd.DataFrame): Dados carregados.

    Returns:
        pd.DataFrame: Dataset com valores monetários convertidos.
    """

    dataset = dataset.copy()

    colunas_monetarias = [
        "comissão",
        "cashback",
        "vendas totais"
    ]

    for coluna in colunas_monetarias:
        dataset[coluna] = (
            dataset[coluna]
            .str.replace("R$ ", "", regex=False)
            .str.replace(".", "", regex=False)
            .astype(float)
        )

    return dataset

def converter_data(dataset):
    """
    Converte a coluna Data para formato datetime.

    Args:
        dataset (pd.DataFrame): Dados carregados.

    Returns:
        pd.DataFrame: Dataset com a data convertida.
    """

    dataset = dataset.copy()

    dataset["Data"] = pd.to_datetime(dataset["Data"])

    return dataset