import csv
from pathlib import Path


def registrar_teste(
    nome_teste: str,
    descricao: str,
    resultado: str,
    decisao: str
):
    """
    Registra o resultado de um teste no CSV consolidado.
    """

    caminho = Path("outputs/resumo_testes.csv")

    caminho.parent.mkdir(exist_ok=True)

    arquivo_existe = caminho.exists()

    with open(caminho, "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)

        if not arquivo_existe:
            writer.writerow([
                "nome_teste",
                "descricao",
                "resultado",
                "decisao"
            ])

        writer.writerow([
            nome_teste,
            descricao,
            resultado,
            decisao
        ])