"""MarvelGraph - MCU Explorer"""
"""filmes, personagens, equipes e Joias do Infinito"""

import json
from pathlib import Path
import networkx as nx

from grafo import criar_grafo_conhecimento, criar_subgrafo_cronologico
from operacoes import menu_operacoes
from visualizacao import visualizar_filmes, visualizar_vizinhanca
from consultas import menu_consultas, buscar_nos, nome_no
from analises import menu_analises


# __file__ é o caminho deste main.py, que está dentro da pasta src.
# parent.parent sobe duas pastas e encontra a raiz do repositório.
RAIZ = Path(__file__).resolve().parent.parent


def carregar_json(nome):
    """Lê um JSON da pasta data independentemente do terminal utilizado."""
    """Abre o arquivo JSON e devolve uma lista de dicionários."""
    with (RAIZ / "data" / nome).open(encoding="utf-8-sig") as arquivo:
        return json.load(arquivo)
    

def carregar_filmes():
    """Preserva a função de carregamento das etapas anteriores."""
    return carregar_json("filmes.json")


def validar_filmes(filmes):
    """Confere os 23 filmes e as duas ordenações distintas."""
    ids = [filme["id"] for filme in filmes]
    cron = [filme["ordem_cronologica"] for filme in filmes]
    lanc = [filme["ordem_lancamento"] for filme in filmes]
    if len(filmes) != 23 or len(set(ids)) != 23:
        raise ValueError("São necessários 23 filmes com IDs únicos.")
    if sorted(cron) != list(range(1, 24)) or sorted(lanc) != list(range(1, 24)):
        raise ValueError("As duas ordens dos filmes devem conter os valores de 1 a 23.")


def validar_base(filmes, personagens, equipes, joias, relacoes):
    """Detecta IDs repetidos, dados incompletos e referências inexistentes."""
    validar_filmes(filmes)
    registros = filmes + personagens + equipes + joias
    ids = [r["id"] for r in registros]
    if len(ids) != len(set(ids)):
        raise ValueError("Existem IDs repetidos na base de conhecimento.")
    if len(ids) < 50:
        raise ValueError("A base possui menos de 50 vértices.")
    for p in personagens:
        if not isinstance(p.get("papeis"), list):
            raise ValueError(f"Papéis de personagem devem ser lista: {p['id']}")
    conhecidos = set(ids)
    ja_vistas = set()
    for r in relacoes:
        orig, tipo, dest = r["origem"], r["relacao"], r["destino"]
        if orig not in conhecidos or dest not in conhecidos:
            raise ValueError(f"Relação tem ID desconhecido: {orig} -> {dest}")
        if not tipo or (orig, tipo, dest) in ja_vistas:
            raise ValueError(f"Relação vazia ou duplicada: {orig}, {tipo}, {dest}")
        ja_vistas.add((orig, tipo, dest))
    

def listar_filmes_cronologica(filmes):
    """Mostra os filmes ordenados pela posição na história do MCU."""
    ordenados = sorted(filmes, key=lambda filme: filme["ordem_cronologica"])
    print("\nMARVELGRAPH — FILMES NA ORDEM CRONOLÓGICA — SAGA DO INFINITO \n")

    for filme in ordenados:
        print(f'{filme["ordem_cronologica"]:02d}. {filme["titulo"]} ({filme["ano_lancamento"]}) — Fase {filme["fase"]}')


def listar_filmes_lancamento(filmes):
    """Mostra os filmes ordenados pela ordem de lançamento dos filmes."""
    ordenados = sorted(filmes, key=lambda filme: filme["ordem_lancamento"])
    print("\nMARVELGRAPH — FILMES NA ORDEM DE LANÇAMENTO — SAGA DO INFINITO \n")

    for filme in ordenados:
        print(f'{filme["ordem_lancamento"]:02d}. {filme["titulo"]} ({filme["ano_lancamento"]}) — Fase {filme["fase"]}')



def menu_visualizacao(grafo):
    """Permite escolher qual parte da linha do tempo será exibida."""
    """Caminho cronológico não usa atalhos semânticos."""
    cronologia = criar_subgrafo_cronologico(grafo)
    while True:
        print("\n--- VISUALIZACAO DO MARVELGRAPH ---")
        print("1 - Visualizar os primeiros 7 filmes")
        print("2 - Visualizar os 23 filmes")
        print("3 - Destacar o caminho de Homem de Ferro até Os Vingadores")
        print("4 - Visualizar vizinhos de uma entidade")
        print("0 - Voltar")
        escolha = input("Escolha: ").strip()
        if escolha == "0": return
        try:
            if escolha == "1":
                visualizar_filmes(grafo, quantidade=7)
            elif escolha == "2":
                visualizar_filmes(grafo)
            elif escolha == "3":
                caminho = nx.shortest_path(cronologia, "filme_homem_de_ferro", "filme_os_vingadores")
                visualizar_filmes(grafo, quantidade=7, caminho_destaque=caminho)
            elif escolha == "4":
                termo = input("Nome ou parte do nome: ").strip()
                encontrados = buscar_nos(grafo, termo) if termo else []
                if not encontrados:
                    print("Nenhum resultado.")
                else:
                    for n in encontrados[:12]:
                        print(f"  {nome_no(grafo, n)} -> {n}")
                    escolhido = input("Digite o ID para visualizar: ").strip()
                    visualizar_vizinhanca(grafo, escolhido)
            else:
                print("Opção inválida.")
        except (ValueError, nx.NetworkXNoPath, nx.NodeNotFound) as erro:
            print("Não foi possível visualizar:", erro)

    
def menu_principal(grafo, filmes):
    """Permite alternar entre consultas visuais e manipulação do grafo."""
    while True:
        print("\n=== MARVELGRAPH — MCU EXPLORER ===")
        print("1 - Linha do tempo e visualizações")
        print("2 - Adicionar/remover/consultar vértices e relações (em memória)")
        print("3 - Buscar filmes, personagens, equipes e joias")
        print("4 - Análises matemáticas")
        print("5 - Listar 23 filmes em ordem cronológica")
        print("6 - Listar 23 filmes em ordem de lançamento")
        print("0 - Sair")
        escolha = input("Escolha: ").strip()
        if escolha == "0": return
        elif escolha == "1": menu_visualizacao(grafo)
        elif escolha == "2": menu_operacoes(grafo)
        elif escolha == "3": menu_consultas(grafo)
        elif escolha == "4": menu_analises(grafo)
        elif escolha == "5": listar_filmes_cronologica(filmes)
        elif escolha == "6": listar_filmes_lancamento(filmes)
        else: print("Opção inválida.")
            

def main():
    # Carregamos e validamos a base dos conhecimentos.
    filmes = carregar_filmes()
    personagens = carregar_json("personagens.json")
    equipes = carregar_json("equipes.json")
    joias = carregar_json("joias.json")
    relacoes = carregar_json("relacionamentos.json")
    
    validar_base(filmes, personagens, equipes, joias, relacoes)

    # Transformamos os registros em nós e relacionamentos.
    grafo = criar_grafo_conhecimento(filmes, personagens, equipes, joias, relacoes)
    print(f"Base validada: {grafo.number_of_nodes()} vértices e {grafo.number_of_edges()} arestas.")
    print("As aparições são uma amostra; ausência de relação NÃO indica ausência no filme.")
    print("ATENÇÃO: a base contém informações da Saga do Infinito e pode revelar spoilers.")

    # Depois da analise no terminal, abrimos o menu visual.
    menu_principal(grafo, filmes)


if __name__ == "__main__":
    main()