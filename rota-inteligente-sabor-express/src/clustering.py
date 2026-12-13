
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans


def agrupar_entregas():

    # Carregar dados
    nos = pd.read_csv("data/nos_bairros.csv")
    pedidos = pd.read_csv("data/pedidos_pico.csv")

    # Relacionar pedidos com coordenadas
    dados = pedidos.merge(
        nos,
        left_on="no_id",
        right_on="id"
    )

    pontos = dados[["x", "y"]].values

    # Aplicar K-Means
    modelo = KMeans(
        n_clusters=2,
        random_state=42,
        n_init=10
    )

    dados["cluster"] = modelo.fit_predict(pontos)

    # Exibir resultados
    print("\nAGRUPAMENTO DE ENTREGAS")
    print("=" * 45)

    for cluster in sorted(dados["cluster"].unique()):

        grupo = dados[dados["cluster"] == cluster]

        print(f"\nZona {cluster + 1}")

        for _, pedido in grupo.iterrows():
            print(
                f"Pedido {pedido['pedido_id']} "
                f"- Bairro: {pedido['nome']}"
            )

        print(f"Total de pedidos: {len(grupo)}")

    # Gerar gráfico
    plt.figure(figsize=(9, 6))

    plt.scatter(
        dados["x"],
        dados["y"],
        c=dados["cluster"],
        cmap="viridis",
        s=100
    )

    plt.scatter(
        modelo.cluster_centers_[:, 0],
        modelo.cluster_centers_[:, 1],
        marker="X",
        s=250,
        color="red",
        label="Centroides"
    )

    for _, pedido in dados.iterrows():
        plt.annotate(
            pedido["pedido_id"],
            (pedido["x"], pedido["y"]),
            xytext=(5, 5),
            textcoords="offset points"
        )

    plt.title("Agrupamento de Entregas - Sabor Express")
    plt.xlabel("Coordenada X")
    plt.ylabel("Coordenada Y")
    plt.legend()
    plt.grid(True)

    plt.savefig(
        "outputs/clusters_entregas.png",
        dpi=150
    )

    plt.close()

    print("\nGrafico salvo em outputs/clusters_entregas.png")

    return dados


if __name__ == "__main__":
    agrupar_entregas()
