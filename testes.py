"""Testes unitários para POO (ex4_poo.py) e manipulação de dados (ex1_dados.py)."""

from datetime import date, timedelta
import unittest

from ex1_dados import (
    filtrar_por_categoria,
    preco_medio,
    produto_mais_caro,
    produtos,
)
from ex4_poo import Produto, ProdutoAlimentar, ProdutoInformatica


class TestProduto(unittest.TestCase):
    """Testes para a classe base Produto e respetivas subclasses."""

    def test_preco_negativo_levanta_excecao(self) -> None:
        with self.assertRaises(ValueError):
            Produto("Teste", -10, 5)

    def test_valor_stock_correcto(self) -> None:
        p = Produto("Teclado", 45.99, 10)
        self.assertAlmostEqual(p.valor_stock(), 459.90, places=2)

    def test_desconto_aplicado(self) -> None:
        p = Produto("Rato", 25.00, 5)
        p.aplicar_desconto(20)  # 20% de desconto
        self.assertAlmostEqual(p.preco, 20.00, places=2)

    def test_calcular_iva_estatico(self) -> None:
        iva = Produto.calcular_iva(100.00)
        self.assertAlmostEqual(iva, 23.00, places=2)

    def test_produto_informatica_str_inclui_garantia(self) -> None:
        item = ProdutoInformatica("Monitor", 199.90, 3, 3)
        self.assertIn("3 anos", str(item))

    def test_produto_alimentar_validade(self) -> None:
        valido = ProdutoAlimentar(
            "Azeite", 8.00, 5, date.today() + timedelta(days=30)
        )
        expirado = ProdutoAlimentar(
            "Leite", 1.00, 2, date.today() - timedelta(days=1)
        )
        self.assertTrue(valido.esta_valido())
        self.assertFalse(expirado.esta_valido())


class TestFuncoesDados(unittest.TestCase):
    """Testes para as funções de manipulação da lista de produtos."""

    def test_filtrar_por_categoria(self) -> None:
        informatica = filtrar_por_categoria(produtos, "Informatica")
        self.assertEqual(len(informatica), 3)
        self.assertTrue(all(p["categoria"] == "Informatica" for p in informatica))

    def test_preco_medio_e_produto_mais_caro(self) -> None:
        media_esperada = sum(p["preco"] for p in produtos) / len(produtos)
        self.assertAlmostEqual(preco_medio(produtos), media_esperada, places=2)

        nome, preco = produto_mais_caro(produtos)
        self.assertEqual(nome, "Secretaria")
        self.assertAlmostEqual(preco, 250.00, places=2)


if __name__ == "__main__":
    unittest.main()