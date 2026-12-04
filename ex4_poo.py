"""Hierarquia de classes para gestão de produtos de loja com POO."""

from datetime import date


class Produto:
    """Classe base que representa um produto genérico em stock."""

    TAXA_IVA = 0.23  # 23% de IVA

    def __init__(self, nome: str, preco: float, stock: int) -> None:
        if stock < 0:
            raise ValueError("O stock inicial não pode ser negativo.")
        self.nome = nome
        self.preco = preco  # Utiliza o setter da @property
        self.stock = stock

    @property
    def preco(self) -> float:
        """Devolve o preço atual do produto."""
        return self._preco

    @preco.setter
    def preco(self, valor: float) -> None:
        """Valida e define o preço, impedindo valores negativos."""
        if valor < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        self._preco = float(valor)

    @staticmethod
    def calcular_iva(preco_base: float) -> float:
        """Calcula o valor do IVA (23%) sobre um preço base."""
        if preco_base < 0:
            raise ValueError("O preço base para cálculo de IVA não pode ser negativo.")
        return round(preco_base * Produto.TAXA_IVA, 2)

    def valor_stock(self) -> float:
        """Calcula o valor total do stock atual deste produto."""
        return round(self.preco * self.stock, 2)

    def aplicar_desconto(self, percentagem: float) -> None:
        """Aplica uma percentagem de desconto ao preço atual do produto."""
        if not (0 <= percentagem <= 100):
            raise ValueError("A percentagem de desconto deve estar entre 0 e 100.")
        fator = 1 - (percentagem / 100.0)
        self.preco = round(self.preco * fator, 2)

    def __str__(self) -> str:
        return (
            f"{self.nome} | Preço: {self.preco:.2f}€ | "
            f"Stock: {self.stock} | Valor Stock: {self.valor_stock():.2f}€"
        )


class ProdutoInformatica(Produto):
    """Subclasse para equipamentos informáticos com garantia em anos."""

    def __init__(
        self, nome: str, preco: float, stock: int, garantia_anos: int
    ) -> None:
        super().__init__(nome, preco, stock)
        if garantia_anos < 0:
            raise ValueError("A garantia em anos não pode ser negativa.")
        self.garantia_anos = garantia_anos

    def __str__(self) -> str:
        return f"{super().__str__()} | Garantia: {self.garantia_anos} anos"


class ProdutoAlimentar(Produto):
    """Subclasse para produtos alimentares com data de validade."""

    def __init__(
        self, nome: str, preco: float, stock: int, validade: date
    ) -> None:
        super().__init__(nome, preco, stock)
        self.validade = validade

    def esta_valido(self, data_referencia: date | None = None) -> bool:
        """Devolve True se a data de validade ainda não tiver expirado."""
        hoje = data_referencia or date.today()
        return self.validade >= hoje

    def __str__(self) -> str:
        estado = "Válido" if self.esta_valido() else "Expirado"
        return (
            f"{super().__str__()} | Validade: {self.validade.isoformat()} "
            f"({estado})"
        )


if __name__ == "__main__":
    # Instanciação de pelo menos 3 objetos de cada subclasse
    itens_informatica = [
        ProdutoInformatica("Portátil Lenovo", 799.00, 4, 3),
        ProdutoInformatica("Teclado Mecânico", 89.90, 10, 2),
        ProdutoInformatica("SSD NVMe 1TB", 74.50, 15, 5),
    ]

    itens_alimentares = [
        ProdutoAlimentar("Azeite Virgem Extra", 8.50, 20, date(2027, 6, 30)),
        ProdutoAlimentar("Café em Grão 1kg", 16.90, 12, date(2026, 12, 31)),
        ProdutoAlimentar("Leite Meio-Gordo", 0.95, 40, date(2025, 1, 10)),
    ]

    # Demonstração de polimorfismo através de uma lista heterogénea
    catalogo_misto: list[Produto] = itens_informatica + itens_alimentares

    print("=== Demonstração de Polimorfismo (__str__ e valor_stock) ===")
    for item in catalogo_misto:
        print(" ", item)

    print("\n=== Exemplo de Desconto e Cálculo de IVA (23%) ===")
    portatil = itens_informatica[0]
    portatil.aplicar_desconto(10)
    iva_portatil = Produto.calcular_iva(portatil.preco)
    print(
        f"  {portatil.nome} após 10% desconto: {portatil.preco:.2f}€ "
        f"| IVA (23%): {iva_portatil:.2f}€"
    )