# MarvelGraph — MCU Explorer

Trabalho final da disciplina de Algoritmos e Estruturas de Dados.

## Objetivo

Desenvolver um **Knowledge Graph** sobre os filmes do Universo Cinematográfico Marvel (MCU), inicialmente para a Saga do Infinito.

## Status

Em desenvolvimento.

## Executar

```bash
python -m pip install -r requirements.txt
python src/main.py
```

Os arquivos `data/*.json` são carregados automaticamente, a partir da pasta do projeto. O programa mostra menus de consulta, edição temporária, visualização e análise.

## Organização

- `data/filmes.json`: filmes e posição cronológica adotada.
- `data/personagens.json`: personagens e propriedades, com 30 registros iniciais.
- `data/equipes.json`: cinco equipes/organizações.
- `data/joias.json`: seis Joias do Infinito.
- `data/relacionamentos.json`: relações semânticas tipadas.
- `pesquisa/aparicoes.csv`: levantamento original  com URLs das fontes.
- `pesquisa/criterios.md`: critérios originais.
- `pesquisa/modelagem.md`: escolhas e limitações da base ampliada.
- `src/grafo.py`: constrói `nx.MultiDiGraph`.
- `src/operacoes.py`: adiciona/remove/consulta vértices e relações (somente memória).
- `src/consultas.py`: busca de entidades e relações.
- `src/analises.py`: graus, caminhos, conectividade, ciclos, diâmetro, excentricidade, Euler/Hamilton/árvore geradora.
- `src/visualizacao.py`: linha do tempo e vizinhanças.
- `src/main.py`: carregamento, validação e menus.

## Regras da modelagem

- Nós representam filmes, personagens, equipes e joias. Classificações como herói/vilão é **atributo de personagem**, não um nó duplicado.
- Relações têm sentido: `personagem -> filme` (aparece_em), `personagem -> equipe` (integra), `filme -> joia` (envolve_joia), etc.
- `filme -> próximo filme` (antecede_cronologicamente) representa **ordem cronológica adotada**, não relação de causa nem obrigatoriedade de assistir nessa ordem.
- Relações com a mesma origem e destino podem coexistir se possuírem tipos diferentes (`MultiDiGraph` evita perda de semântica).
- A lista de aparições é uma **amostra sujeita a expansão posterior**, não um catálogo completo do elenco. Sendo assim, a ausência de uma aresta não demonstra, necessariamente, que o personagem não aparece no filme.
- As relações manuais complementares estão marcadas com `origem_dado: ampliacao_manual`; são exemplos curados que devem ser conferidos antes de alegar cobertura integral.
- A visualização de 23 filmes é especializada em cronologia; a de vizinhança mostra conexões reais do grafo ampliado.
- Excentricidade, raio, diâmetro, ciclos não dirigidos e árvore geradora usam **projeção simples não dirigida**, explicitamente separada do grafo semântico original.
- Teste de Hamilton: analisamos condições necessárias; **não** afirmamos conclusão positiva sem algoritmo de verificação.
- Alterações por menu ocorrem **somente na memória**; reiniciar a execução do programa reconstrói a base a partir dos JSON.