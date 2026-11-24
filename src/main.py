"""MarvelGraph - MCU Explorer"""
"""Ponto de entrada do MarvelGraph (primeiro teste da base de filmes)."""

import json
from pathlib import Path


def carregar_filmes():
    """Abre o arquivo JSON e devolve uma lista de dicionários."""
    # __file__ é o caminho deste main.py, que está dentro da pasta src.
    # parent.parent sobe duas pastas e encontra a raiz do repositório.
    raiz_projeto = Path(__file__).resolve().parent.parent
    caminho = raiz_projeto / "data" / "filmes.json"

    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def validar_filmes(filmes):
    """Confere a quantidade, os identificadores e as ordens cadastradas."""
    ids = [filme["id"] for filme in filmes]
    ordens_cronologicas = [filme["ordem_cronologica"] for filme in filmes]
    ordens_lancamento = [filme["ordem_lancamento"] for filme in filmes]

    if len(filmes) != 23:
        raise ValueError(f"Esperávamos 23 filmes, mas encontramos {len(filmes)}.")

    if len(set(ids)) != len(ids):
        raise ValueError("Há identificadores de filme repetidos.")

    esperado = list(range(1, 24))
    if sorted(ordens_cronologicas) != esperado:
        raise ValueError("A ordem cronológica deve conter cada número de 1 a 23 uma vez.")
    if sorted(ordens_lancamento) != esperado:
        raise ValueError("A ordem de lançamento deve conter cada número de 1 a 23 uma vez.")


def listar_filmes(filmes):
    """Mostra os filmes ordenados pela posição na história do MCU."""
    ordenados = sorted(filmes, key=lambda filme: filme["ordem_cronologica"])
    print("\nMARVELGRAPH — FILMES NA ORDEM CRONOLÓGICA\n")

    for filme in ordenados:
        print(
            f'{filme["ordem_cronologica"]:02d}. {filme["titulo"]} '
            f'({filme["ano_lancamento"]}) — Fase {filme["fase"]}'
        )


def main():
    filmes = carregar_filmes()
    validar_filmes(filmes)
    print(f"Base carregada: {len(filmes)} filmes.")
    listar_filmes(filmes)


if __name__ == "__main__":
    main()