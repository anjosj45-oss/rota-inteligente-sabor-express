
import matplotlib.pyplot as plt


def gerar_grafico_grafo(grafo, coordenadas, rota):

    plt.figure(figsize=(10, 7))

    # Desenhar as ruas
    ruas_desenhadas = set()

    for origem, conexoes in grafo.items():
        x1, y1 = coordenadas[origem]

        for destino, distancia in conexoes:

            identificador = tuple(sorted([origem, destino]))

            if identificador in ruas_desenhadas:
                continue

            ruas_desenhadas.add(identificador)

            x2, y2 = coordenadas[destino]

            plt.plot(
                [x1, x2],
                [y1, y2],
                color="gray",
                linewidth=2,
                zorder=1
            )

            meio_x = (x1 + x2) / 2
            meio_y = (y1 + y2) / 2

            plt.text(
                meio_x,
                meio_y,
                f"{distancia} km",
                fontsize=8
            )

    # Destacar a rota A*
    if rota:
        for i in range(len(rota) - 1):
            x1, y1 = coordenadas[rota[i]]
            x2, y2 = coordenadas[rota[i + 1]]

            plt.plot(
                [x1, x2],
                [y1, y2],
                color="red",
                linewidth=4,
                zorder=2
            )

    # Desenhar os pontos
    for no, (x, y) in coordenadas.items():

        cor = "green" if no == "RESTAURANTE" else "blue"

        plt.scatter(
            x,
            y,
            color=cor,
            s=180,
            zorder=3
        )

        plt.annotate(
            no,
            (x, y),
            xytext=(7, 7),
            textcoords="offset points"
        )

    plt.title("Grafo de Entregas - Sabor Express")
    plt.xlabel("Coordenada X")
    plt.ylabel("Coordenada Y")
    plt.grid(True)

    plt.savefig(
        "outputs/grafo_rotas.png",
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()

    print("Grafico do grafo gerado com sucesso!")


def gerar_comparacao(resultados):

    nomes = [r["algoritmo"] for r in resultados]
    distancias = [r["distancia"] for r in resultados]
    expandidos = [r["nos_expandidos"] for r in resultados]

    fig, eixos = plt.subplots(1, 2, figsize=(12, 5))

    # Comparação de distâncias
    eixos[0].bar(nomes, distancias)
    eixos[0].set_title("Distancia das Rotas")
    eixos[0].set_ylabel("Distancia (km)")

    # Comparação de nós expandidos
    eixos[1].bar(nomes, expandidos)
    eixos[1].set_title("Nos Expandidos")
    eixos[1].set_ylabel("Quantidade")

    plt.suptitle("Comparacao dos Algoritmos de Busca")
    plt.tight_layout()

    plt.savefig(
        "outputs/comparacao_metricas.png",
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()

    print("Grafico comparativo gerado com sucesso!")
