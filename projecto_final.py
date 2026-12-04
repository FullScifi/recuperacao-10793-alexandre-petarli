"""Projeto Final: Análise de Vendas com Pandas, NumPy e Matplotlib."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def executar_analise(caminho_csv: str = "vendas.csv") -> None:
    """Executa a análise exploratória, gera o gráfico 2x2 e exporta o CSV resumo."""
    # 5.1 Preparação dos Dados
    df = pd.read_csv(caminho_csv)
    df["data"] = pd.to_datetime(df["data"])
    df["total"] = df["quantidade"] * df["preco_unitario"]

    print("=== 5.1 Inspeção Inicial dos Dados ===")
    print(df.head())
    print("\nTipos de dados:")
    print(df.dtypes)
    print("\nEstatísticas descritivas:")
    print(df.describe())

    # 5.2 Análises com Pandas
    # 15. Total de vendas por vendedor (groupby + sum)
    vendas_por_vendedor = (
        df.groupby("vendedor", as_index=True)["total"]
        .sum()
        .sort_values(ascending=False)
    )

    # 16. Produto mais vendido por número de unidades totais
    unidades_por_produto = (
        df.groupby("produto")["quantidade"].sum().sort_values(ascending=False)
    )
    produto_mais_vendido_global = unidades_por_produto.index[0]

    # 17. Média de vendas por transação, por vendedor
    media_por_vendedor = df.groupby("vendedor")["total"].mean()
    num_transacoes_por_vendedor = df.groupby("vendedor")["total"].count()

    # 18. Dias em que as vendas superaram 200€
    vendas_diarias = df.groupby(df["data"].dt.date)["total"].sum()
    dias_acima_200 = vendas_diarias[vendas_diarias > 200.0]

    # 19. Correlação entre quantidade vendida e preço unitário
    correlacao = df[["quantidade", "preco_unitario", "total"]].corr()

    print("\n=== 5.2 Resultados da Análise ===")
    print("\n15. Total de vendas por vendedor (€):")
    print(vendas_por_vendedor.round(2))

    print("\n16. Unidades vendidas por produto:")
    print(unidades_por_produto)
    print(
        f"Produto mais vendido: {produto_mais_vendido_global} "
        f"({unidades_por_produto.iloc[0]} unidades)"
    )

    print("\n17. Média de vendas por transação, por vendedor (€):")
    print(media_por_vendedor.round(2))

    print("\n18. Dias em que as vendas superaram 200€:")
    print(dias_acima_200.round(2))

    print("\n19. Matriz de correlação:")
    print(correlacao.round(3))

    # 5.3 Visualização com Matplotlib (layout 2x2)
    cmap = plt.cm.viridis
    cores_vendedores = cmap(np.linspace(0.2, 0.85, len(vendas_por_vendedor)))
    cores_produtos = cmap(np.linspace(0.15, 0.9, len(unidades_por_produto)))

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(
        "Relatório de Vendas — Janeiro 2024",
        fontsize=14,
        fontweight="bold",
    )

    # Gráfico 1 (axes[0, 0]): Barras total por vendedor
    axes[0, 0].bar(
        vendas_por_vendedor.index,
        vendas_por_vendedor.values,
        color=cores_vendedores,
        label="Total Vendas (€)",
    )
    axes[0, 0].set_title("Total de Vendas por Vendedor")
    axes[0, 0].set_xlabel("Vendedor")
    axes[0, 0].set_ylabel("Total (€)")
    axes[0, 0].legend(loc="upper right")
    axes[0, 0].grid(axis="y", linestyle="--", alpha=0.4)

    # Gráfico 2 (axes[0, 1]): Circular (pie) quota de mercado por produto (faturação)
    faturacao_por_produto = df.groupby("produto")["total"].sum()
    axes[0, 1].pie(
        faturacao_por_produto.values,
        labels=faturacao_por_produto.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=cores_produtos[: len(faturacao_por_produto)],
    )
    axes[0, 1].set_title("Quota de Mercado por Produto (Faturação)")
    axes[0, 1].legend(
        faturacao_por_produto.index,
        title="Produtos",
        loc="center left",
        bbox_to_anchor=(1.0, 0.5),
    )

    # Gráfico 3 (axes[1, 0]): Linha evolução das vendas ao longo do tempo
    vendas_diarias_ordenadas = vendas_diarias.sort_index()
    axes[1, 0].plot(
        [str(d) for d in vendas_diarias_ordenadas.index],
        vendas_diarias_ordenadas.values,
        marker="o",
        color=cmap(0.35),
        linewidth=2,
        label="Vendas Diárias (€)",
    )
    axes[1, 0].axhline(
        200.0,
        color=cmap(0.85),
        linestyle="--",
        linewidth=1.5,
        label="Limiar 200€",
    )
    axes[1, 0].set_title("Evolução das Vendas ao Longo do Tempo")
    axes[1, 0].set_xlabel("Data")
    axes[1, 0].set_ylabel("Valor (€)")
    axes[1, 0].tick_params(axis="x", rotation=35)
    axes[1, 0].legend(loc="upper left")
    axes[1, 0].grid(True, linestyle="--", alpha=0.4)

    # Gráfico 4 (axes[1, 1]): Barras horizontais stock vs vendas por produto
    stock_referencia = {
        "Teclado": 12,
        "Monitor": 3,
        "Rato": 8,
        "Cadeira": 5,
        "Caderno": 30,
    }
    produtos_lista = list(unidades_por_produto.index)
    unidades_vendidas_lista = [
        int(unidades_por_produto.get(p, 0)) for p in produtos_lista
    ]
    stock_lista = [stock_referencia.get(p, 0) for p in produtos_lista]

    y_pos = np.arange(len(produtos_lista))
    altura = 0.35

    axes[1, 1].barh(
        y_pos - altura / 2,
        stock_lista,
        height=altura,
        color=cmap(0.25),
        label="Stock Atual (un.)",
    )
    axes[1, 1].barh(
        y_pos + altura / 2,
        unidades_vendidas_lista,
        height=altura,
        color=cmap(0.75),
        label="Unidades Vendidas",
    )
    axes[1, 1].set_yticks(y_pos)
    axes[1, 1].set_yticklabels(produtos_lista)
    axes[1, 1].invert_yaxis()
    axes[1, 1].set_title("Stock vs. Vendas por Produto")
    axes[1, 1].set_xlabel("Quantidade (unidades)")
    axes[1, 1].set_ylabel("Produto")
    axes[1, 1].legend(loc="lower right")
    axes[1, 1].grid(axis="x", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig("relatorio_vendas.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("\nRelatório guardado em relatorio_vendas.png")

    # 5.4 Relatório em CSV
    linhas_resumo = []
    for vendedor in vendas_por_vendedor.index:
        df_vend = df[df["vendedor"] == vendedor]
        top_prod_vendedor = (
            df_vend.groupby("produto")["quantidade"].sum().idxmax()
        )
        linhas_resumo.append(
            {
                "vendedor": vendedor,
                "total_vendas": round(float(vendas_por_vendedor[vendedor]), 2),
                "num_transaccoes": int(num_transacoes_por_vendedor[vendedor]),
                "media_por_transaccao": round(
                    float(media_por_vendedor[vendedor]), 2
                ),
                "produto_mais_vendido": top_prod_vendedor,
            }
        )

    df_resumo = pd.DataFrame(linhas_resumo)
    df_resumo.to_csv("relatorio_final.csv", index=False)
    print("Resumo exportado para relatorio_final.csv:")
    print(df_resumo)


if __name__ == "__main__":
    executar_analise()