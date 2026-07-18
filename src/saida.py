import json
from pathlib import Path


def salvar_resumo(
    arquivo_csv,
    metricas,
    estatistica,
    decisao
):
    """
    Salva os resultados da análise em um arquivo JSON.
    """

    nome_dataset = Path(arquivo_csv).stem

    pasta_saida = Path("outputs") / nome_dataset

    pasta_saida.mkdir(
        parents=True,
        exist_ok=True
    )

    caminho_saida = pasta_saida / "resumo.json"

    resumo = {
        "arquivo": Path(arquivo_csv).name,
        "grupo_recomendado": decisao["grupo_recomendado"],
        "decisao": decisao["decisao"],
        "justificativa": decisao["justificativa"],
        "metricas": metricas.to_dict(
            orient="records"
        ),
        "comparacoes_estatisticas": estatistica.to_dict(
            orient="records"
        )
    }

    with open(
        caminho_saida,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            resumo,
            arquivo,
            ensure_ascii=False,
            indent=4
        )

    return caminho_saida