"""Criação da estrutura inicial do MarvelGraph com NetworkX."""

import networkx as nx


def criar_grafo_filmes(filmes):
    """Cria nós dos filmes e relações de sequência cronológica."""
    grafo = nx.MultiDiGraph()

    # Cada dicionário/filme do JSON transforma-se em um nó/vértice do grafo.
    for filme in filmes:
        grafo.add_node(
            filme["id"],
            tipo="filme",
            titulo=filme["titulo"],
            ano_lancamento=filme["ano_lancamento"],
            fase=filme["fase"],
            ordem_lancamento=filme["ordem_lancamento"],
            ordem_cronologica=filme["ordem_cronologica"],
        )

    # As ligações apontam para o PRÓXIMO filme da lista cronológica.
    ordenados = sorted(filmes, key=lambda filme: filme["ordem_cronologica"])

    for indice in range(len(ordenados) - 1):
        atual = ordenados[indice]
        proximo = ordenados[indice + 1]

        grafo.add_edge(
            atual["id"],
            proximo["id"],
            key="antecede_cronologicamente",
            relacao="antecede_cronologicamente",
        )

    return grafo