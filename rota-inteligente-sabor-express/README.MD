# Sabor Express — Rotas Inteligentes

Projeto acadêmico com dados **sintéticos** para explorar agrupamento de pedidos e busca de caminhos em uma rede simplificada de ruas.

## Problema e objetivos

Uma operação de entregas precisa organizar pedidos por região e encontrar caminhos entre pontos conectados por ruas. O projeto representa essa rede como um grafo, compara algoritmos de busca e agrupa pedidos por coordenadas.

Os dados são simulados e não representam trânsito ou distâncias reais de uma cidade.

## Dados utilizados

Os arquivos CSV ficam na pasta `data/`:

- `nos_bairros.csv`: identificadores, nomes e coordenadas dos pontos.
- `ruas_arestas.csv`: conexões, distâncias simuladas e indicação de mão única.
- `pedidos_pico.csv`: pedidos e seus pontos de entrega.

## Algoritmos e métodos

- **BFS (busca em largura):** explora o grafo por níveis; não otimiza distância em quilômetros.
- **DFS (busca em profundidade):** explora um caminho antes de retroceder; não garante o menor caminho.
- **A\*:** combina o custo percorrido com uma heurística para buscar um caminho de baixo custo.
- **K-Means:** agrupa os pedidos conforme as coordenadas, usando dois grupos nesta configuração.

## Como executar

Requisitos: Python e as bibliotecas `pandas`, `numpy`, `matplotlib` e `scikit-learn`.

Na pasta principal do projeto, execute:

```bash
python src/main.py

## Resultados

Na execução realizada, o K-Means distribuiu os 8 pedidos em dois grupos, com 4 pedidos em cada zona. O programa gerou os gráficos `outputs/clusters_entregas.png`, `outputs/grafo_rotas.png` e `outputs/comparacao_metricas.png`.

A execução terminou com a mensagem “PROJETO EXECUTADO COM SUCESSO!”. Esses resultados correspondem aos dados sintéticos do projeto.