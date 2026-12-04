"""Processamento de ficheiro CSV de vendas utilizando apenas o módulo csv nativo."""

import csv
from pathlib import Path


def processar_vendas_csv(
    caminho_entrada: str = "vendas.csv",
    caminho_saida: str = "resumo_vendas.csv",
) -> None:
    """Lê vendas.csv, calcula métricas por vendedor/produto e grava resumo_vendas.csv."""
    totais_vendedor: dict[str, float] = {}
    transacoes_vendedor: dict[str, int] = {}
    quantidades_produto: dict[str, int] = {}

    with open(caminho_entrada, mode="r", encoding="utf-8", newline="") as f_in:
        leitor = csv.DictReader(f_in)
        for linha in leitor:
            vendedor = linha["vendedor"].strip()
            produto = linha["produto"].strip()
            quantidade = int(linha["quantidade"])
            preco_unitario = float(linha["preco_unitario"])
            total_linha = quantidade * preco_unitario

            # Acumula faturação e número de transações por vendedor
            totais_vendedor[vendedor] = (
                totais_vendedor.get(vendedor, 0.0) + total_linha
            )
            transacoes_vendedor[vendedor] = (
                transacoes_vendedor.get(vendedor, 0) + 1
            )

            # Acumula unidades vendidas por produto
            quantidades_produto[produto] = (
                quantidades_produto.get(produto, 0) + quantidade
            )

    # Determina o produto mais vendido em quantidade total
    produto_mais_vendido = max(
        quantidades_produto.items(), key=lambda item: item[1]
    )

    # Grava o ficheiro resumo_vendas.csv
    with open(caminho_saida, mode="w", encoding="utf-8", newline="") as f_out:
        campos = ["vendedor", "total_vendas", "num_transaccoes"]
        escritor = csv.DictWriter(f_out, fieldnames=campos)
        escritor.writeheader()

        for vendedor, total in totais_vendedor.items():
            escritor.writerow(
                {
                    "vendedor": vendedor,
                    "total_vendas": f"{total:.2f}",
                    "num_transaccoes": transacoes_vendedor[vendedor],
                }
            )

    print("=== Resumo de Vendas por Vendedor ===")
    for vendedor, total in totais_vendedor.items():
        print(
            f"  - {vendedor}: {total:.2f}€ "
            f"({transacoes_vendedor[vendedor]} transações)"
        )

    print(
        f"\nProduto mais vendido (unidades): "
        f"{produto_mais_vendido[0]} ({produto_mais_vendido[1]} unidades)"
    )
    print(f"Ficheiro guardado em: {Path(caminho_saida).resolve()}")


if __name__ == "__main__":
    processar_vendas_csv()