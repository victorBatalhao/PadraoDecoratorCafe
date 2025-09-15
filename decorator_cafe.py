# decorator_cafe.py
from abc import ABC, abstractmethod
from typing import List

# -------------------------
# Component (Beverage)
# -------------------------
class Beverage(ABC):
    """Interface/abstração para bebidas."""
    @abstractmethod
    def get_description(self) -> str:
        ...

    @abstractmethod
    def get_price(self) -> float:
        ...

    # utilitário conveniente que retorna lista de ingredientes (incluindo a bebida base)
    def get_ingredients(self) -> List[str]:
        # por padrão, a descrição base será tratada como ingrediente único
        return [self.get_description()]

# -------------------------
# Concrete Components
# -------------------------
class Espresso(Beverage):
    def get_description(self) -> str:
        return "Espresso"

    def get_price(self) -> float:
        return 3.00

class HouseBlend(Beverage):
    def get_description(self) -> str:
        return "House Blend Coffee"

    def get_price(self) -> float:
        return 2.50

class Tea(Beverage):
    def __init__(self, kind: str = "Black Tea"):
        self.kind = kind

    def get_description(self) -> str:
        return f"Tea ({self.kind})"

    def get_price(self) -> float:
        return 2.00

# -------------------------
# Decorator Base
# -------------------------
class IngredientDecorator(Beverage, ABC):
    """
    Decorator abstrato: implementa a mesma interface de Beverage
    e mantém uma referência para um Beverage "envolvido".
    """
    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    @abstractmethod
    def get_description(self) -> str:
        ...

    @abstractmethod
    def get_price(self) -> float:
        ...

    def get_ingredients(self) -> List[str]:
        """
        Retorna a lista de ingredientes da camada interna + essa camada.
        Isso facilita visualizar os ingredientes adicionados em ordem.
        """
        # percorre a cadeia chamando o método recursivamente
        inner = []
        if hasattr(self._beverage, "get_ingredients"):
            inner = self._beverage.get_ingredients()
        else:
            inner = [self._beverage.get_description()]
        # adiciona a descrição desta camada como ingrediente (curto)
        return inner + [self._short_name()]

    @abstractmethod
    def _short_name(self) -> str:
        """Nome curto do ingrediente, usado em get_ingredients."""
        ...

# -------------------------
# Concrete Decorators (ingredientes)
# -------------------------
class Milk(IngredientDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Milk"

    def get_price(self) -> float:
        return self._beverage.get_price() + 0.50

    def _short_name(self) -> str:
        return "Milk"

class Sugar(IngredientDecorator):
    def __init__(self, beverage: Beverage, packets: int = 1):
        super().__init__(beverage)
        self.packets = max(1, int(packets))

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Sugar x{self.packets}"

    def get_price(self) -> float:
        # sugar quase grátis, mas adiciona valor por pacote (ex: 0.05)
        return self._beverage.get_price() + 0.05 * self.packets

    def _short_name(self) -> str:
        return f"Sugar x{self.packets}"

class Vanilla(IngredientDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Vanilla Syrup"

    def get_price(self) -> float:
        return self._beverage.get_price() + 0.70

    def _short_name(self) -> str:
        return "Vanilla Syrup"

class Caramel(IngredientDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Caramel"

    def get_price(self) -> float:
        return self._beverage.get_price() + 0.80

    def _short_name(self) -> str:
        return "Caramel"

class WhippedCream(IngredientDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Whipped Cream"

    def get_price(self) -> float:
        return self._beverage.get_price() + 0.60

    def _short_name(self) -> str:
        return "Whipped Cream"

# Exemplo: decorator que adiciona porção extra (tamanho)
class ExtraShot(IngredientDecorator):
    def __init__(self, beverage: Beverage, shots: int = 1):
        super().__init__(beverage)
        self.shots = max(1, int(shots))

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Extra Shot x{self.shots}"

    def get_price(self) -> float:
        # cada shot adicional tem preço
        return self._beverage.get_price() + 0.90 * self.shots

    def _short_name(self) -> str:
        return f"Extra Shot x{self.shots}"

# -------------------------
# Utilitários de apresentação (interface do cliente)
# -------------------------
def format_order(beverage: Beverage) -> str:
    """
    Gera uma string organizada mostrando bebida, ingredientes (em ordem)
    e preço final formatado.
    """
    description = beverage.get_description()
    price = beverage.get_price()
    ingredients = beverage.get_ingredients()
    # a primeira descrição pode ser longa (contém cadeia), então pegamos o base:
    # ingredientes já trazem itens separados; mantemos essa lista limpa.
    ingredients_display = " -> ".join(ingredients)
    return (
        f"Descrição Final: {description}\n"
        f"Ingredientes (ordem): {ingredients_display}\n"
        f"Preço Final: R$ {price:.2f}"
    )

# -------------------------
# Testes simples / demonstração
# -------------------------
def _demo():
    print("=== Demonstração do Decorator Pattern para Café ===\n")

    # 1) Espresso simples
    e1 = Espresso()
    print("1) Espresso simples:")
    print(format_order(e1))
    print()

    # 2) Espresso com milk e sugar
    e2 = Milk(Espresso())
    e2 = Sugar(e2, packets=2)
    print("2) Espresso + Milk + Sugar x2:")
    print(format_order(e2))
    print()

    # 3) House Blend com Vanilla, Caramel e Whipped Cream
    h = HouseBlend()
    h = Vanilla(h)
    h = Caramel(h)
    h = WhippedCream(h)
    print("3) House Blend + Vanilla + Caramel + Whipped Cream:")
    print(format_order(h))
    print()

    # 4) Tea com 2 shots extras e 1x sugar
    t = Tea(kind="Green Tea")
    t = ExtraShot(t, shots=2)
    t = Sugar(t)
    print("4) Green Tea + ExtraShot x2 + Sugar:")
    print(format_order(t))
    print()

    # 5) Encadeamento longo (multiples ingredientes)
    b = Espresso()
    for decorator in (ExtraShot, Vanilla, Milk, Sugar, Caramel, WhippedCream):
        if decorator is Sugar:
            b = decorator(b, packets=3)
        elif decorator is ExtraShot:
            b = decorator(b, shots=1)
        else:
            b = decorator(b)
    print("5) Espresso com cadeia longa de ingredientes:")
    print(format_order(b))
    print()

# -------------------------
# Unit-like tests (simples asserts)
# -------------------------
def run_basic_tests():
    # Test preço básico
    assert abs(Espresso().get_price() - 3.00) < 1e-6

    # Test decorator soma
    bev = Espresso()
    bev = Milk(bev)          # +0.50 => 3.50
    bev = Sugar(bev, 2)      # +0.10 => 3.60
    assert abs(bev.get_price() - 3.60) < 1e-6

    # Test ingredientes order
    ingredients = bev.get_ingredients()
    # deve terminar com Milk e Sugar x2
    assert ingredients[-2] == "Milk"
    assert "Sugar x2" in ingredients[-1] or ingredients[-1].startswith("Sugar")

    # Test ExtraShot multiplicador
    s = Espresso()
    s = ExtraShot(s, shots=2)  # +1.80 => 4.80
    assert abs(s.get_price() - 4.80) < 1e-6

    # Test descrição concat
    desc = Vanilla(HouseBlend()).get_description()
    assert "House Blend Coffee" in desc and "Vanilla" in desc

    print("Todos os testes básicos passaram.")

# -------------------------
# Quando executado como script
# -------------------------
if __name__ == "__main__":
    _demo()
    run_basic_tests()
