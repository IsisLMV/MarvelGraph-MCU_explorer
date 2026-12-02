"""Propriedades e algoritmos de teoria dos grafos aplicados ao MarvelGraph.

Grafo original = MultiDiGraph, com sentidos e relações múltiplas.
Projeção simples não dirigida = Graph, usada apenas nas análises indicadas.
"""
from collections import Counter
import networkx as nx
from consultas import nome_no


def projecao_simples(grafo):
    """Ignora orientações e funde arestas paralelas (SEM alterar o original)."""
    return nx.Graph(grafo)


def resumo_grafo(grafo):
    """Imprime estatísticas fundamentais de nós e arestas."""
    print("\n=== RESUMO DO GRAFO ===")
    print("Grafo dirigido:", grafo.is_directed())
    print("Multigrafo:", grafo.is_multigraph())
    print("Vértices:", grafo.number_of_nodes())
    print("Arestas:", grafo.number_of_edges())
    print("Tipos de nós:", dict(Counter(d.get("tipo") for _, d in grafo.nodes(data=True))))
    print("Tipos de relações:", dict(Counter(d.get("relacao") for *_, d in grafo.edges(data=True))))

    print("\nCinco maiores graus TOTAIS (entradas + saídas):")
    for no, grau in sorted(grafo.degree, key=lambda item: item[1], reverse=True)[:5]:
        print(f"  {nome_no(grafo, no)}: grau {grau}; ",
              f"entrada {grafo.in_degree(no)}, saída {grafo.out_degree(no)}")


def analisar_conectividade_ciclos(grafo):
    """Distingue conectividade forte/fraca de ciclos em diferentes projeções."""
    print("\n=== CONECTIVIDADE E CICLOS ===")
    frac = list(nx.weakly_connected_components(grafo))
    fort = list(nx.strongly_connected_components(grafo))
    print("Componentes fracamente conexas:", len(frac))
    print("Componentes fortemente conexas:", len(fort))
    print("É fracamente conexo:", nx.is_weakly_connected(grafo))
    print("É fortemente conexo:", nx.is_strongly_connected(grafo))
    print("É DAG (sem ciclos dirigidos):", nx.is_directed_acyclic_graph(grafo))

    # Projeção não dirigida: ciclos não podem ser interpretados como dirigidos.
    simples = projecao_simples(grafo)
    ciclos = nx.cycle_basis(simples)
    print("Ciclos básicos na projeção não dirigida:", len(ciclos))
    if ciclos:
        exemplo = ciclos[0]
        print("Exemplo de ciclo não dirigido:", " -> ".join(nome_no(grafo, n) for n in exemplo+[exemplo[0]]))


def analisar_distancias_diametro(grafo):
    """Calcula excentricidade e diâmetro em componente não dirigida conectada."""
    print("\n=== DISTÂNCIAS E DIÂMETRO ===")
    simples = projecao_simples(grafo)
    componentes = sorted(nx.connected_components(simples), key=len, reverse=True)
    print("Componentes conexas na projeção:", len(componentes))
    maior = simples.subgraph(componentes[0]).copy()
    print(f"Maior componente: {maior.number_of_nodes()} vértices")
    if len(componentes) > 1:
        print("Atenção: não existe diâmetro finito global para todo o grafo desconexo.")
    ecc = nx.eccentricity(maior)
    diam = max(ecc.values())
    raio = min(ecc.values())
    print("Diâmetro (maior componente não dirigida):", diam)
    print("Raio (maior componente não dirigida):", raio)
    centros = [nome_no(grafo, n) for n, e in ecc.items() if e == raio]
    print("Centro(s) da maior componente:", ", ".join(sorted(centros)[:5]))
    print("Excentricidades de exemplo:")
    for n in sorted(ecc, key=lambda n: ecc[n], reverse=True)[:3]:
        print(f"  {nome_no(grafo, n)}: {ecc[n]}")
    print("OBS: distâncias contam arestas, não tempo entre filmes.")


def analisar_euler_hamilton_geradora(grafo):
    """Não confunde resultados verificáveis com heurísticas sobre Hamilton."""
    print("\n=== EULER, HAMILTON E ÁRVORE GERADORA ===")
    simples = projecao_simples(grafo)
    print("Possui circuito euleriano (dirigido original):", nx.is_eulerian(grafo))
    print("Possui circuito euleriano (projeção simples):", nx.is_eulerian(simples))
    print("Possui trilha euleriana (projeção simples):", nx.has_eulerian_path(simples))

    # Condições necessárias para existir um CICLO hamiltoniano.
    # Não aplicamos busca exaustiva (fatoriais podem inviabilizar a apresentação).
    if not nx.is_strongly_connected(grafo):
        print("Ciclo hamiltoniano DIRIGIDO: não existe, pois o grafo não é fortemente conexo.")
    else:
        print("Ciclo hamiltoniano DIRIGIDO: não determinado (busca custosa).")

    if not nx.is_connected(simples):
        print("Ciclo hamiltoniano NÃO DIRIGIDO: não existe (grafo desconexo).")
    elif any(grau < 2 for _, grau in simples.degree):
        print("Ciclo hamiltoniano NÃO DIRIGIDO: não existe (há vértices de grau menor que 2).")
    elif next(nx.bridges(simples), None) is not None:
        print("Ciclo hamiltoniano NÃO DIRIGIDO: não existe (há ponte).")
    else:
        print("Ciclo hamiltoniano NÃO DIRIGIDO: não determinado (necessária investigação mais custosa).")

    floresta = nx.minimum_spanning_tree(simples)  # pesos unitários implícitos
    print("Vértices na árvore/floresta geradora:", floresta.number_of_nodes())
    print("Arestas na árvore/floresta geradora:", floresta.number_of_edges())
    print("Componentes na floresta:", nx.number_connected_components(floresta))
    print("OBS: a árvore/ floresta opera na PROJEÇÃO NÃO DIRIGIDA, não no grafo semântico.")


def consultar_caminho(grafo):
    """Mostra menor caminho dirigido ou sem considerar sentidos, com relações."""
    print("\n--- CAMINHO ENTRE ENTIDADES ---")
    origem = input("ID de origem: ").strip()
    destino = input("ID de destino: ").strip()
    modo = input("Respeitar as setas? (s/n): ").strip().lower()
    if modo not in {"s", "n"}:
        print("Responda s ou n.")
        return
    base = grafo if modo == "s" else projecao_simples(grafo)
    try:
        caminho = nx.shortest_path(base, source=origem, target=destino)
    except (nx.NetworkXNoPath, nx.NodeNotFound) as erro:
        print("Não foi possível encontrar caminho:", erro)
        return
    print("Distância:", len(caminho) - 1, "arestas")
    print("Caminho:")
    for i, n in enumerate(caminho):
        print(" ",nome_no(grafo,n))
        if i+1 < len(caminho):
            prox = caminho[i+1]
            # Consulta o original para mostrar que tipos de relação produzem este passo.
            if grafo.has_edge(n,prox):
                relações = list(grafo[n][prox].keys())
                print("     --[", ", ".join(relações),"]-->", sep="")
            elif grafo.has_edge(prox,n):
                relações = list(grafo[prox][n].keys())
                print("     <--[", ", ".join(relações),"]--", sep="")


def menu_analises(grafo):
    while True:
        print("\n--- TEORIA DOS GRAFOS ---")
        print("1 - Resumo e grau dos vértices")
        print("2 - Conectividade e ciclos")
        print("3 - Excentricidade, raio e diâmetro")
        print("4 - Euler, Hamilton e árvore geradora")
        print("5 - Menor caminho entre duas entidades")
        print("0 - Voltar")
        escolha = input("Escolha: ").strip()
        if escolha == "0": return
        elif escolha == "1": resumo_grafo(grafo)
        elif escolha == "2": analisar_conectividade_ciclos(grafo)
        elif escolha == "3": analisar_distancias_diametro(grafo)
        elif escolha == "4": analisar_euler_hamilton_geradora(grafo)
        elif escolha == "5": consultar_caminho(grafo)
        else: print("Opção inválida.")