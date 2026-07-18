from pathlib import Path


def gerar_relatorio(
    arquivo_csv,
    metricas,
    estatistica,
    decisao
):
    """
    Gera um relatório Markdown com os resultados da análise.
    """

    nome_dataset = Path(arquivo_csv).stem

    pasta_saida = Path("outputs") / nome_dataset

    pasta_saida.mkdir(
        parents=True,
        exist_ok=True
    )

    caminho_relatorio = pasta_saida / "relatorio.md"

    with open(
        caminho_relatorio,
        "w",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write("# Análise do Teste A/B\n\n")

        arquivo.write("## Decisão\n\n")

        arquivo.write(
            f"**Grupo recomendado:** "
            f"{decisao['grupo_recomendado']}\n\n"
        )

        arquivo.write(
            f"**Decisão:** "
            f"{decisao['decisao']}\n\n"
        )

        arquivo.write("## Justificativa\n\n")

        arquivo.write(
            f"{decisao['justificativa']}\n\n"
        )

        arquivo.write("## Métricas por grupo\n\n")

        arquivo.write(
            "| Grupo | Compradores | Vendas totais | "
            "Lucro | Margem |\n"
        )

        arquivo.write(
            "|---|---:|---:|---:|---:|\n"
        )

        for _, linha in metricas.iterrows():

            arquivo.write(
                f"| {linha['Grupos de usuários']} "
                f"| {linha['compradores']} "
                f"| R$ {linha['vendas_totais']:,.2f} "
                f"| R$ {linha['lucro']:,.2f} "
                f"| {linha['margem']:.2%} |\n"
            )

        arquivo.write("\n")

        arquivo.write("## Análise estatística\n\n")

        arquivo.write(
            "| Comparação | Estatística t | "
            "P-valor | Significativo |\n"
        )

        arquivo.write(
            "|---|---:|---:|---|\n"
        )

        for _, linha in estatistica.iterrows():

            significativo = (
                "Sim"
                if linha["significativo"]
                else "Não"
            )

            arquivo.write(
                f"| {linha['grupo_a']} × "
                f"{linha['grupo_b']} "
                f"| {linha['estatistica_t']:.4f} "
                f"| {linha['p_valor']:.4g} "
                f"| {significativo} |\n"
            )

        arquivo.write("\n")

    return caminho_relatorio