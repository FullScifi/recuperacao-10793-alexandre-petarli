"""Módulo com funções de manipulação e análise de dados de produtos."""

produtos = [
    {"nome": "Teclado", "preco": 45.99, "categoria": "Informatica", "stock": 12},
    {"nome": "Rato", "preco": 25.00, "categoria": "Informatica", "stock": 8},
    {"nome": "Monitor", "preco": 199.90, "categoria": "Informatica", "stock": 3},
    {"nome": "Cadeira", "preco": 120.00, "categoria": "Mobiliario", "stock": 5},
    {"nome": "Secretaria", "preco": 250.00, "categoria": "Mobiliario", "stock": 2},
    {"nome": "Caneta", "preco": 1.50, "categoria": "Papelaria", "stock": 50},
    {"nome": "Caderno", "preco": 3.80, "categoria": "Papelaria", "stock": 30},
]


def filtrar_por_categoria(produtos: list[dict], categoria: str) -> list[dict]:
    """Devolve uma lista de produtos pertencentes à categoria indicada."""
    return [
        p for p in produtos if p["categoria"].lower() == categoria.strip().lower()
    ]


def preco_medio(produtos: list[dict]) -> float:
    """Calcula o preço médio de todos os produtos."""
    if not produtos:
        raise ValueError("A lista de produtos não pode estar vazia.")
    return sum(p["preco"] for p in produtos) / len(produtos)


def produto_mais_caro(produtos: list[dict]) -> tuple[str, float]:
    """Devolve o nome e o preço do produto mais caro."""
    if not produtos:
        raise ValueError("A lista de produtos não pode estar vazia.")
    mais_caro = max(produtos, key=lambda p: p["preco"])
    return mais_caro["nome"], mais_caro["preco"]


def valor_total_stock(produtos: list[dict]) -> dict[str, float]:
    """Calcula o valor total em stock (preco * stock) para cada produto."""
    return {
        p["nome"]: round(p["preco"] * p["stock"], 2) for p in produtos
    }


def ordenar_por_preco(
    produtos: list[dict], decrescente: bool = False
) -> list[dict]:
    """Devolve uma nova lista de produtos ordenada por preço."""
    return sorted(produtos, key=lambda p: p["preco"], reverse=decrescente)


if __name__ == "__main__":
    print("=== 1. Filtrar por categoria ('Informatica') ===")
    for item in filtrar_por_categoria(produtos, "Informatica"):
        print(f"  - {item['nome']}: {item['preco']:.2f}€ (stock: {item['stock']})")

    print("\n=== 2. Preço médio dos produtos ===")
    print(f"  Preço médio: {preco_medio(produtos):.2f}€")

    print("\n=== 3. Produto mais caro ===")
    nome_caro, preco_caro = produto_mais_caro(produtos)
    print(f"  {nome_caro} — {preco_caro:.2f}€")

    print("\n=== 4. Valor total em stock por produto ===")
    for nome, valor in valor_total_stock(produtos).items():
        print(f"  - {nome}: {valor:.2f}€")

    print("\n=== 5. Ordenar por preço (crescente e decrescente) ===")
    print("  Crescente:")
    for item in ordenar_por_preco(produtos, decrescente=False):
        print(f"    * {item['nome']}: {item['preco']:.2f}€")

    print("  Decrescente:")
    for item in ordenar_por_preco(produtos, decrescente=True):
        print(f"    * {item['nome']}: {item['preco']:.2f}€")