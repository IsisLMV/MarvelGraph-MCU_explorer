"""Consultas por entidades e seus relacionamentos no MarvelGraph."""


def nome_no(grafo, identificador):
    """Devolve o nome de exibição do nó, ou o próprio ID em último caso."""
    dados = grafo.nodes[identificador]
    return dados.get("titulo") or dados.get("nome") or identificador


def buscar_nos(grafo, texto, tipo=None):
    """Busca texto no nome, título, codinome ou ID, sem diferenciar maiúsculas."""
    alvo = texto.casefold().strip()
    encontrados = []
    for identificador, dados in grafo.nodes(data=True):
        if tipo and dados.get("tipo") != tipo:
            continue
        valores = (identificador, nome_no(grafo, identificador), dados.get("codinome") or "")
        if any(alvo in str(valor).casefold() for valor in valores):
            encontrados.append(identificador)
    return sorted(encontrados, key=lambda x: nome_no(grafo, x).casefold())


def mostrar_entidade(grafo, identificador):
    """Apresenta as propriedades e as conexões que chegam e saem do nó."""
    if identificador not in grafo:
        raise ValueError("Entidade inexistente no grafo.")

    print(f"\n{nome_no(grafo, identificador)} [{identificador}]")
    for campo, valor in grafo.nodes[identificador].items():
        print(f"  {campo}: {valor}")

    saidas = list(grafo.out_edges(identificador, keys=True, data=True))
    entradas = list(grafo.in_edges(identificador, keys=True, data=True))
    print(f"  Arestas de saída: {len(saidas)} | Arestas de entrada: {len(entradas)}")
    print("\n  Relações de saída:")
    for _, destino, key, _ in saidas:
        print(f"  - {key} -> {nome_no(grafo, destino)}")
    print("\n  Relações de entrada:")
    for origem, _, key, _ in entradas:
        print(f"  - {nome_no(grafo, origem)} -> {key}")
    if grafo.nodes[identificador].get("tipo") == "personagem":
        print("\n  OBS: as aparições cadastradas são uma amostra, não uma filmografia completa.")


def menu_consultas(grafo):
    """Menu independente para explorar entidades dos quatro tipos."""
    while True:
        print("\n--- CONSULTAR O MARVELGRAPH ---")
        print("1 - Buscar por nome ou ID")
        print("2 - Listar entidades de um tipo")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()
        if opcao == "0":
            return
        if opcao == "1":
            termo = input("Parte do nome, codinome ou ID: ").strip()
            if not termo:
                print("Digite pelo menos um caractere.")
                continue
            encontrados = buscar_nos(grafo, termo)
            if not encontrados:
                print("Nenhuma entidade encontrada.")
            else:
                print(f"Encontradas {len(encontrados)} entidades:")
                for no in encontrados:
                    print(f"  {no}: {nome_no(grafo, no)}")
                escolhido = input("ID para detalhar (Enter cancela): ").strip()
                if escolhido:
                    try:
                        mostrar_entidade(grafo, escolhido)
                    except ValueError as erro:
                        print("Erro:", erro)
        elif opcao == "2":
            tipo = input("Tipo (filme/personagem/equipe/joia): ").strip().lower()
            if tipo not in {"filme", "personagem", "equipe", "joia"}:
                print("Tipo desconhecido.")
                continue
            encontrados = sorted((n for n, d in grafo.nodes(data=True)
                                   if d.get("tipo") == tipo),
                                   key=lambda n: nome_no(grafo, n).casefold())
            print(f"{len(encontrados)} entidades do tipo '{tipo}':")
            for n in encontrados:
                print(f" - {nome_no(grafo, n)} [{n}]")
        else:
            print("Opção inválida.")