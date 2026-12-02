"""MarvelGraph - MCU Explorer"""
"""Ponto de entrada do MarvelGraph (primeiro teste da base de filmes)."""

import json
from pathlib import Path

import networkx as nx
from grafo import criar_grafo_filmes
from operacoes import menu_operacoes
from visualizacao import visualizar_filmes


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


def menu_visualizacao(grafo):
    """Permite escolher qual parte da linha do tempo sera exibida."""
    while True:
        print("\n--- VISUALIZACAO DO MARVELGRAPH ---")
        print("1 - Visualizar os primeiros 7 filmes")
        print("2 - Visualizar os 23 filmes")
        print("3 - Destacar o caminho de Homem de Ferro até Os Vingadores")
        print("0 - Encerrar")

        try:
            opcao = input("Escolha uma opção: ").strip()
        except EOFError:
            break

        if opcao == "0":
            break
        elif opcao == "1":
            visualizar_filmes(grafo, quantidade=7)
        elif opcao == "2":
            visualizar_filmes(grafo)
        elif opcao == "3":
            try:
                caminho = nx.shortest_path(
                    grafo,
                    source="filme_homem_de_ferro",
                    target="filme_os_vingadores",
                )
                visualizar_filmes(grafo, quantidade=7, caminho_destaque=caminho)
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                print("Não existe caminho entre os filmes no grafo atual.")
        else:
            print("Opção inválida. Digite 0, 1, 2 ou 3.")


def menu_principal(grafo):
    """Permite alternar entre consultas visuais e manipulação do grafo."""
    while True:
        print("\n=== MARVELGRAPH - MENU PRINCIPAL ===")
        print("1 - Visualizar o grafo de filmes")
        print("2 - Manipular e consultar vértices e arestas")
        print("0 - Encerrar")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            return
        elif opcao == "1":
            menu_visualizacao(grafo)
        elif opcao == "2":
            menu_operacoes(grafo)
        else:
            print("Opção invalida.")
            

def main():
    filmes = carregar_filmes()
    validar_filmes(filmes)
    print(f"Base carregada: {len(filmes)} filmes.")
    listar_filmes(filmes)

    # Transformamos os registros em nós e relacionamentos.
    grafo = criar_grafo_filmes(filmes)
    print("\n--- PRIMEIRO GRAFO DO MARVELGRAPH ---")
    print(f"Vértices: {grafo.number_of_nodes()}")
    print(f"Arestas: {grafo.number_of_edges()}")
    print(f"É dirigido? {grafo.is_directed()}")

    # Consultando uma propriedade de um nó.
    id_filme = "filme_homem_de_ferro"
    print(f"\nFilme consultado: {grafo.nodes[id_filme]['titulo']}")
    print(f"Grau de entrada: {grafo.in_degree(id_filme)}")
    print(f"Grau de saída: {grafo.out_degree(id_filme)}")

    # Encontrando um caminho seguindo as relações cronológicas.
    inicio = "filme_homem_de_ferro"
    destino = "filme_os_vingadores"
    caminho = nx.shortest_path(grafo, source=inicio, target=destino)

    print("\nCaminho cronológico de Homem de Ferro até Os Vingadores:")
    for id_no_caminho in caminho:
        print(" -", grafo.nodes[id_no_caminho]["titulo"])
    print(f"Distância: {len(caminho) - 1} arestas")

    # Depois da analise no terminal, abrimos o menu visual.
    menu_principal(grafo)


if __name__ == "__main__":
    main()