
import pandas as pd
import math


def carregar_grafo():
    ruas = pd.read_csv("data/ruas_arestas.csv")
    nos = pd.read_csv("data/nos_bairros.csv")

    grafo = {}

    # Criar todos os nós
    for _, no in nos.iterrows():
        grafo[no["id"]] = []

    # Criar as conexões entre os nós
    for _, rua in ruas.iterrows():
        origem = rua["origem"]
        destino = rua["destino"]
        distancia = float(rua["distancia_km"])
        mao_unica = str(rua["mao_unica"]).strip().lower()

        grafo[origem].append((destino, distancia))

        if mao_unica == "nao":
            grafo[destino].append((origem, distancia))

    # Organizar as coordenadas dos pontos
    coordenadas = {}

    for _, no in nos.iterrows():
        coordenadas[no["id"]] = (
            float(no["x"]),
            float(no["y"])
        )

    return grafo, coordenadas


def distancia_euclidiana(p1, p2):
    return math.hypot(
        p1[0] - p2[0],
        p1[1] - p2[1]
    )


if __name__ == "__main__":
    grafo, coordenadas = carregar_grafo()

    print("GRAFO DA SABOR EXPRESS")
    print("=" * 45)

    for no, conexoes in grafo.items():
        print(f"\n{no}:")

        for destino, distancia in conexoes:
            print(f" -> {destino}: {distancia} km")

    print("\nTotal de nós:", len(grafo))
    print("Total de coordenadas:", len(coordenadas))
