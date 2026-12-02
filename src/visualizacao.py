"""Visualizacoes da sequencia cronologica de filmes do MarvelGraph.

Nesta etapa, são desenhadas apenas as relações 'antecede_cronologicamente'.
As ligações entre personagens e filmes serão acrescentadas mais tarde.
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
        and "ordem_cronologica" in dados and "titulo" in dados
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

    # Quatro colunas funcionam bem para até 8 filmes. Para os 23 filmes,
    # seis colunas reduzem o numero de linhas (de 6 para 4) e deixam
    # espaco para o título e para as setas na janela do computador.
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

    # Distribuicao dos nós: cada linha inverte a direcao (zigue-zague).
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
    # Diferente de ax.set_title(), fig.suptitle() não depende do espaço do eixo.
    figura.suptitle(
        "MarvelGraph — Linha do tempo da Saga do Infinito",
        fontsize=17, fontweight="semibold", y=0.965
    )
    eixo = figura.add_axes([0.05, 0.15, 0.90, 0.74])
    eixo.set_aspect("equal", adjustable="box")
    eixo.axis("off")

    # Limites explícitos: mantém margem para círculos e pontas de setas.
    # Nao usamos tight_layout(), que pode comprimir a área do desenho.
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


def visualizar_vizinhanca(grafo, identificador, salvar_em=None, mostrar=True):
    """Desenha a vizinhança DIRETA de um nó em formato radial.

    Vizinhos são selecionados sem considerar a direção, mas as setas do
    grafo original são mantidas. Se houver muitos, exibimos só os primeiros
    para não produzir uma figura ilegível; o grafo completo NÃO é alterado.
    """
    if identificador not in grafo:
        raise ValueError(f"Entidade inexistente: {identificador}")

    vizinhos = set(grafo.predecessors(identificador)) | set(grafo.successors(identificador))
    vizinhos_ordenados = sorted(vizinhos, key=lambda n:
                              grafo.nodes[n].get("nome", grafo.nodes[n].get("titulo", n)).casefold())
    limite = 14
    visiveis = vizinhos_ordenados[:limite]
    conjunto = {identificador, *visiveis}

    # Posição central (0,0) e distribuição dos vizinhos na circunferência.
    pos = {identificador: (0.0, 0.0)}
    for i, n in enumerate(visiveis):
        angulo = 2 * math.pi * i / max(1, len(visiveis))
        pos[n] = (4.5 * math.cos(angulo), 4.5 * math.sin(angulo))

    parte = grafo.subgraph(conjunto).copy()
    arestas = [(u, v, k) for u, v, k in parte.edges(keys=True)
               if u == identificador or v == identificador]
    tipos = {"filme": "#BFDBFE", "personagem": "#FDE68A",
             "equipe": "#C4B5FD", "joia": "#86EFAC"}
    cores = [tipos.get(parte.nodes[n].get("tipo"), "#E5E7EB") for n in parte.nodes]
    tamanhos = [3600 if n == identificador else 2600 for n in parte.nodes]
    rotulos = {n: textwrap.fill(parte.nodes[n].get("nome") or
               parte.nodes[n].get("titulo") or n, 13) for n in parte.nodes}

    figura, eixo = plt.subplots(figsize=(14, 10))
    eixo.axis("off")
    figura.suptitle("MarvelGraph — vizinhança de " +
                   (grafo.nodes[identificador].get("nome") or
                    grafo.nodes[identificador].get("titulo") or identificador),
                   fontsize=15, y=.98)
    nx.draw_networkx_nodes(parte, pos, node_color=cores, node_size=tamanhos,
                           edgecolors="#64748B", linewidths=1, ax=eixo)
    nx.draw_networkx_edges(parte, pos, edgelist=arestas,
                           arrows=True, arrowstyle="-|>", arrowsize=12,
                           node_size=2600, edge_color="#64748B", width=1.4, ax=eixo)
    nx.draw_networkx_labels(parte, pos, labels=rotulos, font_size=7.5,
                            font_weight="bold", ax=eixo)
    eixo.set_xlim(-6.2, 6.2)
    eixo.set_ylim(-6, 6)
    eixo.set_aspect("equal")
    figura.legend(handles=[Patch(facecolor=c, edgecolor="#64748B", label=t.title())
                           for t,c in tipos.items()],
                  loc="lower center", ncol=4, frameon=False)
    if len(vizinhos_ordenados) > len(visiveis):
        figura.text(.5, .09, f"Mostrando {len(visiveis)} de {len(vizinhos_ordenados)} vizinhos diretos.",
                    ha="center", fontsize=10)
    figura.subplots_adjust(top=.92, bottom=.14)
    if salvar_em:
        figura.savefig(salvar_em, dpi=140)
    if mostrar:
        plt.show()
    plt.close(figura)