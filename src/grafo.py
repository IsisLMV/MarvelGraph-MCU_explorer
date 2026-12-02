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


def criar_grafo_conhecimento(filmes, personagens, equipes, joias, relacionamentos):
    """Integra as quatro categorias de nós e os relacionamentos semânticos.

    Mantém a sequência cronológica criada na etapa anterior.
    Uma relação só é adicionada se seus dois nós já existirem.
    """
    grafo = criar_grafo_filmes(filmes)

    # A coluna 'tipo' identifica cada família de entidades.
    for tipo, registros in (
        ("personagem", personagens),
        ("equipe", equipes),
        ("joia", joias),
    ):
        for registro in registros:
            identificador = registro["id"]
            if grafo.has_node(identificador):
                raise ValueError(f"ID duplicado entre entidades: {identificador}")
            propriedades = {k: v for k, v in registro.items() if k != "id"}
            grafo.add_node(identificador, tipo=tipo, **propriedades)

    for registro in relacionamentos:
        origem = registro["origem"]
        destino = registro["destino"]
        relacao = registro["relacao"]
        if not grafo.has_node(origem) or not grafo.has_node(destino):
            raise ValueError(f"Aresta {origem} -> {destino} referencia nó inexistente")
        if grafo.has_edge(origem, destino, key=relacao):
            raise ValueError(f"Relacionamento duplicado: {origem} -{relacao}-> {destino}")
        propriedades = {k: v for k, v in registro.items()
                        if k not in ("origem", "destino", "relacao")}
        grafo.add_edge(origem, destino, key=relacao, relacao=relacao, **propriedades)

    return grafo


def criar_subgrafo_cronologico(grafo):
    """Separa só os filmes e as arestas de cronologia, sem atalhos semânticos."""
    subgrafo = nx.DiGraph()
    for identificador, dados in grafo.nodes(data=True):
        if dados.get("tipo") == "filme":
            subgrafo.add_node(identificador, **dados)
    for u, v, dados in grafo.edges(data=True):
        if dados.get("relacao") == "antecede_cronologicamente":
            subgrafo.add_edge(u, v)
    return subgrafo