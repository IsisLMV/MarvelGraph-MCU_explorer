"""Visualizacoes da sequencia cronologica de filmes do MarvelGraph.

Nesta etapa, sao desenhadas apenas as relacoes 'antecede_cronologicamente'.
As ligacoes entre personagens e filmes serao acrescentadas mais tarde.
"""

import math
import textwrap

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Patch


# Uma cor por fase da Saga do Infinito.
CORES_FASES = {
    1: "#BFD8FF",  # azul claro
    2: "#D4C6FF",  # lilas claro
    3: "#FFE2AD",  # amarelo claro
}


def visualizar_filmes(grafo, quantidade=None, caminho_destaque=None, salvar_em=None, mostrar=True):
    """Desenha filmes em ordem cronológica, com destaque opcional para um caminho.

    quantidade: número de filmes, a partir do primeiro da cronologia.
                None mostra todos.
    caminho_destaque: lista de IDs obtida, por exemplo, com nx.shortest_path().
    salvar_em: caminho opcional para gravar uma imagem PNG.
    mostrar: se False, não abre uma janela (útil para testes).
    """
    # Separamos apenas os nós cujo tipo é 'filme'.
    filmes = [
        id_no for id_no, dados in grafo.nodes(data=True)
        if dados.get("tipo") == "filme"
    ]

    # Organizamos os IDs usando a propriedade dos respectivos nós.
    filmes.sort(key=lambda id_no: grafo.nodes[id_no]["ordem_cronologica"])

    if not filmes:
        raise ValueError("O grafo não possui nós do tipo 'filme'.")

    if quantidade is None:
        quantidade = len(filmes)

    if not isinstance(quantidade, int) or not 1 <= quantidade <= len(filmes):
        raise ValueError(f"Escolha uma quantidade entre 1 e {len(filmes)}.")

    selecionados = filmes[:quantidade]
    conjunto_selecionados = set(selecionados)
    caminho_destaque = caminho_destaque or []

    if not set(caminho_destaque).issubset(conjunto_selecionados):
        raise ValueError("O caminho destacado possui filmes fora da visualização.")

    # Quatro colunas funcionam bem para ate 8 filmes. Para os 23 filmes,
    # seis colunas reduzem o numero de linhas (de 6 para 4) e deixam
    # espaco para o titulo e para as setas na janela do computador.
    if quantidade <= 8:
        colunas = min(4, quantidade)
        tamanho_figura = (13.5, 7.0)
        tamanho_no = 9000
        tamanho_fonte = 9
        largura_rotulo = 14
    elif quantidade <= 15:
        colunas = 5
        tamanho_figura = (15.0, 8.3)
        tamanho_no = 6800
        tamanho_fonte = 8
        largura_rotulo = 13
    else:
        colunas = 6
        tamanho_figura = (16.0, 9.2)
        tamanho_no = 6500
        tamanho_fonte = 8.4
        largura_rotulo = 13

    # Distribuicao dos nos: cada linha inverte a direcao (zigue-zague).
    # Passo horizontal e vertical = 4.0 unidades de coordenada.
    passo_x = 4.0
    passo_y = 4.0
    numero_linhas = math.ceil(quantidade / colunas)
    posicoes = {}
    for indice, id_no in enumerate(selecionados):
        linha = indice // colunas
        coluna = indice % colunas
        if linha % 2 == 1:
            coluna = colunas - 1 - coluna
        posicoes[id_no] = (coluna * passo_x, -linha * passo_y)

    # Selecionamos SOMENTE as conexões cronológicas entre os filmes exibidos.
    arestas = [
        (origem, destino)
        for origem, destino, dados in grafo.edges(data=True)
        if (
            origem in conjunto_selecionados
            and destino in conjunto_selecionados
            and dados.get("relacao") == "antecede_cronologicamente"
        )
    ]

    arestas_destacadas = set(zip(caminho_destaque, caminho_destaque[1:]))
    arestas_normais = [aresta for aresta in arestas if aresta not in arestas_destacadas]
    arestas_realces = [aresta for aresta in arestas if aresta in arestas_destacadas]

    figura = plt.figure(figsize=tamanho_figura)

    # Reservamos faixas FIXAS da figura para titulo (acima) e legenda (abaixo).
    # Diferente de ax.set_title(), fig.suptitle() nao depende do espaco do eixo.
    figura.suptitle(
        "MarvelGraph — Linha do tempo da Saga do Infinito",
        fontsize=17, fontweight="semibold", y=0.965
    )
    eixo = figura.add_axes([0.05, 0.15, 0.90, 0.74])
    eixo.set_aspect("equal", adjustable="box")
    eixo.axis("off")

    # Limites explicitos: mantem margem para circulos e pontas de setas.
    # Nao usamos tight_layout(), que pode comprimir a area do desenho.
    margem_x = 2.0
    margem_y = 1.8
    eixo.set_xlim(-margem_x, (colunas - 1) * passo_x + margem_x)
    eixo.set_ylim(-(numero_linhas - 1) * passo_y - margem_y, margem_y)

    cores = [CORES_FASES[grafo.nodes[id_no]["fase"]] for id_no in selecionados]
    contornos = ["#BD3D35" if id_no in caminho_destaque else "#4B5563"
                 for id_no in selecionados]
    espessuras = [2.6 if id_no in caminho_destaque else 1.2
                  for id_no in selecionados]

    # Desenho dos vértices.
    nx.draw_networkx_nodes(
            grafo, posicoes, nodelist=selecionados,
            node_color=cores, node_size=tamanho_no,
            edgecolors=contornos, linewidths=espessuras,
            ax=eixo,
    )

    # Envolvemos títulos longos em várias linhas para facilitar a leitura.
    rotulos = {
        id_no: textwrap.fill(grafo.nodes[id_no]["titulo"], width=largura_rotulo)
        for id_no in selecionados
    }
    
    #Desenho dos nomes.
    nx.draw_networkx_labels(
            grafo, posicoes, labels=rotulos,
            font_size=tamanho_fonte, font_weight="bold", font_color="#1F2937",
            ax=eixo,
    )
    # Desenho dos relacionamentos/ das arestas (arrows = True significa que tem sentido).
    nx.draw_networkx_edges(
        grafo, posicoes, edgelist=arestas_normais,
        arrows=True, arrowstyle="-|>", arrowsize=20,
        node_size=tamanho_no, edge_color="#64748B", width=1.8,
        ax=eixo,
    )

    if arestas_realces:
        nx.draw_networkx_edges(
            grafo, posicoes, edgelist=arestas_realces,
            arrows=True, arrowstyle="-|>", arrowsize=23,
            node_size=tamanho_no, edge_color="#BD3D35", width=3.0,
            ax=eixo,
        )

    legenda = [
        Patch(facecolor=cor, edgecolor="#4B5563", label=f"Fase {fase}")
        for fase, cor in CORES_FASES.items()
    ]
    if caminho_destaque:
        legenda.append(
            Patch(facecolor="white", edgecolor="#BD3D35", label="Caminho destacado")
        )
    figura.legend(
        handles=legenda, loc="lower center", ncol=len(legenda),
        bbox_to_anchor=(0.5, 0.045), frameon=False
    )

    if salvar_em is not None:
        figura.savefig(salvar_em, dpi=150)

    if mostrar:
        plt.show()
    plt.close(figura)