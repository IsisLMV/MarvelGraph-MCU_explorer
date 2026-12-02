# Modelagem e proveniência — versão integrada

## Tipos

- `filme`: filme e atributos de lançamento/cronologia.
- `personagem`: nome, codinome e papéis narrativos (papéis podem mudar).
- `equipe`: equipes/organizações relevantes ao período.
- `joia`: uma das seis Joias do Infinito.

## Tipos de aresta

- `antecede_cronologicamente`: filme -> filme seguinte na ordenação adotada.
- `aparece_em`: personagem -> filme. **Amostral**; não forma filmografia integral.
- `integra`: personagem -> equipe/organização.
- `envolve_joia`: filme -> joia. **Não implica posse** da joia por um personagem.
- `antagoniza`: personagem -> filme em que tem papel antagonista.
- `enfrenta`: personagem -> personagem, relação de conflito selecionada.

## Proveniência e revisão

- As primeiras 30 aparições foram convertidas da contribuição da colega (`pesquisa/aparicoes.csv`), preservando as URLs em `fonte`.
- As demais relações foram adicionadas como exemplos selecionados e identificadas por `origem_dado: ampliacao_manual`. A base é demonstrativa, não exaustiva.
- Fontes oficiais úteis para revisar a expansão:
  - https://www.marvel.com/articles/movies/empire-magazine-reveals-six-different-avengers-infinity-war-covers
  - https://www.marvel.com/articles/movies/captain-marvel-big-game-spot
  - https://www.marvel.com/articles/comics/ant-man-and-the-wasp-prelude
  - https://www.marvel.com/characters/loki/
  - https://www.marvel.com/articles/movies/marvel-studios-black-panther-brings-wakanda-to-london
  - https://movies.disney.com/avengers-endgame
- Alguns nomes, períodos e aparições podem sofrer variações de interpretação, especialmente flashbacks, cenas pós-créditos, viagens no tempo e identidades alternativas.
- Para demonstrar, use consultas **positivas** (relações existentes) e evite concluir que uma ausência de registro é ausência no MCU.
- `papeis` descreve o percurso geral do personagem na saga, não uma condição fixa em todos os filmes.

## Como reproduzir análises

Inicie `python src/main.py` e selecione `4` no menu principal. Para mostrar um caminho rico em diferentes tipos de entidades, use a opção 5 e peça uma rota não dirigida entre dois personagens, observando que ela ignora o sentido das arestas apenas para análise topológica.
