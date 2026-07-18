import pandas as pd


def tomar_decisao(
    metricas: pd.DataFrame,
    estatistica: pd.DataFrame
) -> dict:
    """
    Define qual grupo deve ser recomendado para escala.

    A decisão é baseada no grupo com maior lucro e na
    significância estatística das comparações.

    Args:
        metricas (pd.DataFrame): Métricas consolidadas por grupo.
        estatistica (pd.DataFrame): Comparações estatísticas entre grupos.

    Returns:
        dict: Resultado da decisão.
    """

    indice_maior_lucro = metricas["lucro"].idxmax()

    grupo_recomendado = metricas.loc[
        indice_maior_lucro,
        "Grupos de usuários"
    ]

    comparacoes_do_melhor_grupo = estatistica[
        (estatistica["grupo_a"] == grupo_recomendado)
        |
        (estatistica["grupo_b"] == grupo_recomendado)
    ]

    todas_significativas = (
        comparacoes_do_melhor_grupo["significativo"].all()
    )

    if todas_significativas:

        decisao = "Escalar"

        justificativa = (
            f"{grupo_recomendado} apresentou o maior lucro "
            "e diferença estatisticamente significativa "
            "em relação aos demais grupos."
        )

    else:

        decisao = "Resultado inconclusivo"

        justificativa = (
            f"{grupo_recomendado} apresentou o maior lucro, "
            "mas a diferença em relação a pelo menos um grupo "
            "não foi estatisticamente significativa."
        )

    return {
        "grupo_recomendado": grupo_recomendado,
        "decisao": decisao,
        "justificativa": justificativa
    }