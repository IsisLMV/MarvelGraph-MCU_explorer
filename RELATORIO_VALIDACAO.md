# Validação técnica da integração — MarvelGraph

## Contagens validadas

- 23 filmes + 30 personagens + 5 equipes/organizações + 6 Joias do Infinito = **64 nós**.
- **188 arestas**: 22 cronológicas + 166 semânticas (incluindo as 30 do CSV).
- Tipos de aresta semântica: 115 `aparece_em`, 22 `integra`, 21 `envolve_joia`, 5 `antagoniza`, 3 `enfrenta`.
- 0 referências de nós inexistentes no `relacionamentos.json`.
- 0 relações duplicadas (mesma origem, tipo e destino).

## Análises matemáticas executadas

- Grafo original: direcionado, multigrafo, fracamente conexo; não fortemente conexo, sem ciclos dirigidos.
- Componentes fracamente conexas: 1; fortemente conexas: 64.
- Na projeção simples não dirigida: diâmetro 5, raio 3, 120 ciclos de uma base de ciclos.
- Ciclo euleriano: não; ciclo hamiltoniano dirigido: não (falha na conexão forte); ciclo hamiltoniano não dirigido: não (há nó(s) de grau menor que 2).
- Árvore geradora na projeção simples: 64 nós e 63 arestas.

As métricas matemáticas se referem à base salva, **antes** de edições temporárias no menu. Se os dados mudarem, execute novamente as análises.

## Testes

- Executado `python -m unittest discover -s tests -v`: 5 testes passaram.
- Verificados carregamento e validação de JSON, caminho cronológico separado do grafo geral, busca, adição/remoção de nó e aresta, e conexão fraca/forte.
- Visualizações de sete e 23 filmes e vizinhança de Tony Stark geradas em modo sem interface gráfica (Matplotlib Agg).

## Limitações

- Relações de aparição são uma amostra; não há garantias de cobertura completa.
- Expansão manual deve ser revisada contra fontes oficiais quando possível.
- Análises de excentricidade/diâmetro/ciclos não dirigidos/árvore geradora usam projeção **não dirigida** com arestas paralelas fundidas.
- Visualização de vizinhança limita a quantidade de vizinhos mostrados para garantir legibilidade.
- CRUD não grava automaticamente nos arquivos JSON.
