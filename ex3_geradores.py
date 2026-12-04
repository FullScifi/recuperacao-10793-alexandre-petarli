"""Implementação de geradores para sequências e leitura linha a linha de CSV."""

import csv
from typing import Iterator


def fibonacci(n: int) -> Iterator[int]:
    """Gera os primeiros n números da sequência de Fibonacci."""
    if n < 0:
        raise ValueError("O número de termos 'n' não pode ser negativo.")

    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def ler_csv_linha_a_linha(caminho: str) -> Iterator[dict[str, str]]:
    """Gera um dicionário por linha de um ficheiro CSV sem carregar tudo em memória."""
    with open(caminho, mode="r", encoding="utf-8", newline="") as ficheiro:
        leitor = csv.DictReader(ficheiro)
        for linha in leitor:
            # Remove espaços extra nas chaves e valores
            yield {
                chave.strip(): (valor.strip() if valor is not None else "")
                for chave, valor in linha.items()
            }


def filtrar_vendas(caminho: str, vendedor: str) -> Iterator[dict[str, str]]:
    """Gera apenas as linhas do CSV correspondentes ao vendedor indicado."""
    alvo = vendedor.strip().lower()
    for linha in ler_csv_linha_a_linha(caminho):
        if linha.get("vendedor", "").lower() == alvo:
            yield linha


if __name__ == "__main__":
    print("=== Sequência de Fibonacci (10 termos) ===")
    print(list(fibonacci(10)))

    print("\n=== Vendas da Ana (via gerador filtrar_vendas) ===")
    for linha in filtrar_vendas("vendas.csv", "Ana"):
        print(" ", linha)