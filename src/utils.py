from pathlib import Path


def arquivo_existe(caminho):
    return Path(caminho).exists()