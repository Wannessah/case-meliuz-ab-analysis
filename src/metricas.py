import pandas as pd


def adicionar_metricas(dataset: pd.DataFrame) -> pd.DataFrame:
    """
    Adiciona métricas calculadas ao dataset linha a linha.

    Args:
        dataset (pd.DataFrame): Dataset tratado.

    Returns:
        pd.DataFrame: Dataset enriquecido com métricas diárias.
    """

    dataset = dataset.copy()

    # Lucro diário
    dataset["lucro"] = (
        dataset["comissão"] - dataset["cashback"]
    )

    return dataset


def calcular_metricas_grupo(dataset: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula métricas consolidadas por grupo do teste A/B.

    Args:
        dataset (pd.DataFrame): Dataset tratado e enriquecido.

    Returns:
        pd.DataFrame: Métricas consolidadas por grupo.
    """

    resultado = (
        dataset
        .groupby("Grupos de usuários")
        .agg(
            compradores=("compradores", "sum"),
            comissão=("comissão", "sum"),
            cashback=("cashback", "sum"),
            vendas_totais=("vendas totais", "sum"),
            lucro=("lucro", "sum")
        )
        .reset_index()
    )

    # Métricas consolidadas
    resultado["margem"] = (
        resultado["lucro"] / resultado["vendas_totais"]
    )

    resultado["ticket_medio"] = (
        resultado["vendas_totais"] / resultado["compradores"]
    )

    resultado["cashback_medio"] = (
        resultado["cashback"] / resultado["compradores"]
    )

    return resultado