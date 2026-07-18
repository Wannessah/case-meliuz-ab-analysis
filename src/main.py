import argparse

from leitura import carregar_dataset
from validacao import converter_moeda, converter_data
from estatistica import comparar_grupos
from decisao import tomar_decisao
from saida import salvar_resumo
from relatorio import gerar_relatorio
from consolidado import registrar_teste
from utils import arquivo_existe

from metricas import (
    adicionar_metricas,
    calcular_metricas_grupo
)

def main():
    parser = argparse.ArgumentParser(
        description="Análise automatizada de testes A/B do Méliuz"
    )

    parser.add_argument(
        "arquivo_csv",
        help="Caminho do arquivo CSV que será analisado"
    )

    args = parser.parse_args()

    if not arquivo_existe(args.arquivo_csv):
        print("❌ Arquivo não encontrado.")
        return

    print("📂 Carregando dataset...")
    dataset = carregar_dataset(args.arquivo_csv)

    print("🔄 Tratando os dados...")
    dataset = converter_moeda(dataset)
    dataset = converter_data(dataset)

    print("📊 Calculando métricas...")
    dataset = adicionar_metricas(dataset)
    metricas = calcular_metricas_grupo(dataset)

    print("📈 Realizando análise estatística...")
    estatistica = comparar_grupos(dataset)

    print("🎯 Tomando decisão...")
    decisao = tomar_decisao(metricas, estatistica)

    caminho_resumo = salvar_resumo(
        args.arquivo_csv,
        metricas,
        estatistica,
        decisao
    )

    caminho_relatorio = gerar_relatorio(
        args.arquivo_csv,
        metricas,
        estatistica,
        decisao
    )

    registrar_teste(
        nome_teste=dataset["Parceiro"].iloc[0],
        descricao="Teste A/B de cashback entre diferentes grupos de usuários.",
        resultado=decisao["justificativa"],
        decisao=decisao["decisao"]
    )

    print("\n" + "=" * 50)
    print("RESULTADO DA ANÁLISE")
    print("=" * 50)

    print(f"\nGrupo recomendado: {decisao['grupo_recomendado']}")
    print(f"Decisão: {decisao['decisao']}")
    
    print("\nJustificativa:")
    print(decisao["justificativa"])

    print(f"\n📄 Resumo salvo em: {caminho_resumo}")
    print(f"📝 Relatório salvo em: {caminho_relatorio}")
    print("\n📊 Teste registrado em: outputs/resumo_testes.csv")


if __name__ == "__main__":
    main()