
import heapq
from collections import deque

from grafo import distancia_euclidiana


# ==========================================
# BFS - BUSCA EM LARGURA
# ==========================================

def bfs(grafo, inicio, objetivo):
    fila = deque([[inicio]])
    visitados = {inicio}
    nos_expandidos = 0

    while fila:
        caminho = fila.popleft()
        atual = caminho[-1]
        nos_expandidos += 1

        if atual == objetivo:
            return caminho, nos_expandidos

        for vizinho, peso in grafo[atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(caminho + [vizinho])

    return [], nos_expandidos


# ==========================================
# DFS - BUSCA EM PROFUNDIDADE
# ==========================================

def dfs(grafo, inicio, objetivo):
    pilha = [[inicio]]
    visitados = set()
    nos_expandidos = 0

    while pilha:
        caminho = pilha.pop()
        atual = caminho[-1]

        if atual in visitados:
            continue

        visitados.add(atual)
        nos_expandidos += 1

        if atual == objetivo:
            return caminho, nos_expandidos

        vizinhos = grafo[atual]

        for vizinho, peso in reversed(vizinhos):
            if vizinho not in visitados:
                pilha.append(caminho + [vizinho])

    return [], nos_expandidos


# ==========================================
# A* - BUSCA HEURISTICA
# ==========================================

def a_estrela(grafo, coordenadas, inicio, objetivo):

    # Calcula uma escala segura para a heurística.
    # Assim ela não superestima o custo restante.
    escala = float("inf")

    for origem, conexoes in grafo.items():
        for destino, peso in conexoes:
            distancia = distancia_euclidiana(
                coordenadas[origem],
                coordenadas[destino]
            )

            if distancia > 0:
                escala = min(escala, peso / distancia)

    if escala == float("inf"):
        escala = 0

    def heuristica(no):
        return escala * distancia_euclidiana(
            coordenadas[no],
            coordenadas[objetivo]
        )

    fila = [(heuristica(inicio), 0, inicio)]

    custos = {inicio: 0}
    anteriores = {}
    nos_expandidos = 0

    while fila:
        f_atual, custo_atual, atual = heapq.heappop(fila)

        # Ignorar entradas antigas da fila
        if custo_atual > custos.get(atual, float("inf")):
            continue

        nos_expandidos += 1

        if atual == objetivo:
            caminho = [atual]

            while atual in anteriores:
                atual = anteriores[atual]
                caminho.append(atual)

            caminho.reverse()

            return caminho, custo_atual, nos_expandidos

        for vizinho, peso in grafo[atual]:
            novo_custo = custo_atual + peso

            if novo_custo < custos.get(vizinho, float("inf")):
                custos[vizinho] = novo_custo
                anteriores[vizinho] = atual

                novo_f = novo_custo + heuristica(vizinho)

                heapq.heappush(
                    fila,
                    (novo_f, novo_custo, vizinho)
                )

    return [], float("inf"), nos_expandidos
