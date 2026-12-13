
import time

from grafo import carregar_grafo
from busca import bfs, dfs, a_estrela
from clustering import agrupar_entregas
from visualizacao import (
    gerar_grafico_grafo,
    gerar_comparacao
)


def calcular_distancia(grafo, caminho):

    total = 0

    for i in range(len(caminho) - 1):

        atual = caminho[i]
        proximo = caminho[i + 1]

        for vizinho, peso in grafo[atual]:

            if vizinho == proximo:
                total += peso
                break

    return total


def executar_busca(nome, funcao, grafo, inicio, objetivo,
                   coordenadas=None):

    tempo_inicio = time.perf_counter()

    if nome == "A*":

        caminho, custo, expandidos = funcao(
            grafo, coordenadas, inicio, objetivo
        )

    else:

        caminho, expandidos = funcao(
            grafo, inicio, objetivo
        )

        custo = calcular_distancia(grafo, caminho)

    tempo_ms = (time.perf_counter() - tempo_inicio) * 1000

    print(f"\nAlgoritmo: {nome}")
    print("Rota:", " -> ".join(caminho))
    print(f"Distancia: {custo:.2f} km")
    print("Nos expandidos:", expandidos)
    print(f"Tempo: {tempo_ms:.4f} ms")

    return {
        "algoritmo": nome,
        "distancia": custo,
        "nos_expandidos": expandidos,
        "tempo_ms": tempo_ms,
        "caminho": caminho
    }


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

print("=" * 55)
print("       SABOR EXPRESS - ROTA INTELIGENTE")
print("=" * 55)

# 1. Carregar o grafo
grafo, coordenadas = carregar_grafo()

inicio = "RESTAURANTE"
objetivo = "D"

# 2. Executar algoritmos de busca
resultados = []

resultados.append(
    executar_busca("BFS", bfs, grafo, inicio, objetivo)
)

resultados.append(
    executar_busca("DFS", dfs, grafo, inicio, objetivo)
)

resultado_astar = executar_busca(
    "A*", a_estrela, grafo,
    inicio, objetivo, coordenadas
)

resultados.append(resultado_astar)

# 3. Exibir comparacao
print("\n" + "=" * 55)
print("RESUMO COMPARATIVO")
print("=" * 55)

for resultado in resultados:

    print(
        f"{resultado['algoritmo']}: "
        f"{resultado['distancia']:.2f} km | "
        f"{resultado['nos_expandidos']} nos expandidos"
    )

# 4. Executar K-Means
print("\n" + "=" * 55)
print("AGRUPAMENTO DE ENTREGAS")
print("=" * 55)

agrupar_entregas()

# 5. Gerar graficos
print("\n" + "=" * 55)
print("GERANDO VISUALIZACOES")
print("=" * 55)

gerar_grafico_grafo(
    grafo,
    coordenadas,
    resultado_astar["caminho"]
)

gerar_comparacao(resultados)

print("\nPROJETO EXECUTADO COM SUCESSO!")
