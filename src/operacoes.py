"""Operações de manipulação do MarvelGraph na memória.

OBS: Nesta etapa, mudanças feitas pelo menu NÃO alteram os arquivos JSON.
Ao encerrar e executar novamente, o programa reconstrói o grafo original.
"""


def adicionar_no(grafo, identificador, tipo, **propriedades):
    """Cria um novo vértice com ID único e propriedades opcionais."""
    identificador = identificador.strip()
    tipo = tipo.strip()
    if not identificador or not tipo:
        raise ValueError("O identificador e o tipo não podem estar vazios.")
    if grafo.has_node(identificador):
        raise ValueError(f"O vértice '{identificador}' já existe.")
    grafo.add_node(identificador, tipo=tipo, **propriedades)


def remover_no(grafo, identificador):
    """Exclui um vértice e todas as arestas que passam por ele."""
    if not grafo.has_node(identificador):
        raise ValueError(f"O vértice '{identificador}' não existe.")
    grafo.remove_node(identificador)


def adicionar_relacionamento(grafo, origem, destino, relacao):
    """Cria uma aresta dirigida e identificada por seu tipo de relação."""
    relacao = relacao.strip()
    if not relacao:
        raise ValueError("O nome da relação não pode estar vazio.")
    if not grafo.has_node(origem) or not grafo.has_node(destino):
        raise ValueError("Ambos os vértices precisam existir antes da relação.")
    if grafo.has_edge(origem, destino, key=relacao):
        raise ValueError("Essa relação já existe entre os dois vértices.")
    grafo.add_edge(origem, destino, key=relacao, relacao=relacao)


def remover_relacionamento(grafo, origem, destino, relacao):
    """Remove somente a relação especificada entre dois vértices."""
    if not grafo.has_edge(origem, destino, key=relacao):
        raise ValueError("Não existe essa relação entre os vértices informados.")
    grafo.remove_edge(origem, destino, key=relacao)


def consultar_no(grafo, identificador):
    """Retorna as propriedades de um vértice, sem alterar o grafo."""
    if not grafo.has_node(identificador):
        raise ValueError(f"O vértice '{identificador}' não existe.")
    return dict(grafo.nodes[identificador])


def consultar_relacionamentos(grafo, identificador):
    """Lista arestas que saem e que chegam ao vértice, respeitando direções."""
    if not grafo.has_node(identificador):
        raise ValueError(f"O vértice '{identificador}' não existe.")
    saidas = [
        (destino, dados["relacao"])
        for _, destino, _, dados in grafo.out_edges(identificador, keys=True, data=True)
    ]
    entradas = [
        (origem, dados["relacao"])
        for origem, _, _, dados in grafo.in_edges(identificador, keys=True, data=True)
    ]
    return entradas, saidas


def menu_operacoes(grafo):
    """Interface textual simples para testar as operações de CRUD."""
    while True:
        print("\n--- OPERAÇÕES NO GRAFO (somente em memória) ---")
        print("1 - Adicionar vértice")
        print("2 - Remover vértice")
        print("3 - Consultar vértice e seus relacionamentos")
        print("4 - Adicionar relacionamento")
        print("5 - Remover relacionamento")
        print("0 - Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            return
        try:
            if opcao == "1":
                identificador = input("ID do novo vértice: ").strip()
                tipo = input("Tipo (personagem, filme, equipe etc.): ").strip()
                nome = input("Nome para exibição: ").strip()
                adicionar_no(grafo, identificador, tipo, nome=nome)
                print("Vértice adicionado!")
            elif opcao == "2":
                identificador = input("ID a remover: ").strip()
                remover_no(grafo, identificador)
                print("Vértice removido, inclusive suas arestas incidentes.")
            elif opcao == "3":
                identificador = input("ID a consultar: ").strip()
                dados = consultar_no(grafo, identificador)
                entradas, saidas = consultar_relacionamentos(grafo, identificador)
                print("Propriedades:", dados)
                print("Arestas de entrada:", entradas)
                print("Arestas de saída:", saidas)
            elif opcao == "4":
                origem = input("ID de origem: ").strip()
                destino = input("ID de destino: ").strip()
                relacao = input("Nome da relação: ").strip()
                adicionar_relacionamento(grafo, origem, destino, relacao)
                print("Relacionamento adicionado!")
            elif opcao == "5":
                origem = input("ID de origem: ").strip()
                destino = input("ID de destino: ").strip()
                relacao = input("Nome da relação: ").strip()
                remover_relacionamento(grafo, origem, destino, relacao)
                print("Relacionamento removido!")
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print("Erro:", erro)
        print(f"Grafo atual: {grafo.number_of_nodes()} vertices, "
              f"{grafo.number_of_edges()} arestas.")