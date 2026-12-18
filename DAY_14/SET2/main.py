from collections import deque
from dataclasses import dataclass
from functools import total_ordering
from typing import Generic, TypeVar


@total_ordering
@dataclass
class Product:
    sku: str
    name: str
    category: str
    quantity: int
    reorder_level: int

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sku == other.sku

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sku < other.sku


@dataclass
class Supplier:
    supplier_id: str
    name: str


T = TypeVar("T")


class Repository(Generic[T]):
    def __init__(self):
        self._items: dict[str, T] = {}

    def add(self, key: str, item: T):
        if key in self._items:
            raise ValueError(f"{key} already exists")
        self._items[key] = item

    def get(self, key: str) -> T:
        return self._items[key]

    def remove(self, key: str):
        return self._items.pop(key)

    def all(self) -> list[T]:
        return list(self._items.values())


class InventoryManager:
    def __init__(self):
        self.products: dict[str, Product] = {}
        self.activity = deque(maxlen=10)

    def add(self, product):
        if product.sku in self.products:
            raise ValueError("SKU already exists")
        if product.quantity < 0 or product.reorder_level < 0:
            raise ValueError("Stock and reorder level cannot be negative")
        self.products[product.sku] = product
        self.activity.append(f"ADD {product.sku}: {product.quantity}")

    def update(self, sku, quantity):
        if quantity < 0:
            raise ValueError("Stock cannot be negative")
        p = self.products[sku]
        self.activity.append(f"UPDATE {sku}: {p.quantity} -> {quantity}")
        p.quantity = quantity

    def remove(self, sku):
        p = self.products.pop(sku)
        self.activity.append(f"REMOVE {sku}: {p.quantity}")

    def low_stock(self):
        return [p for p in self.products.values()
                if p.quantity <= p.reorder_level]


def main():
    inventory = InventoryManager()
    sample = [
        Product("SKU-101", "Keyboard", "Electronics", 18, 8),
        Product("SKU-102", "Mouse", "Electronics", 5, 10),
        Product("SKU-103", "Desk Chair", "Furniture", 12, 4),
        Product("SKU-104", "Notebook", "Stationery", 40, 15),
        Product("SKU-105", "Pen Set", "Stationery", 9, 12),
        Product("SKU-106", "Monitor", "Electronics", 7, 5)
    ]
    for p in sample:
        inventory.add(p)
    inventory.update("SKU-102", 4)
    inventory.update("SKU-104", 35)
    inventory.remove("SKU-106")
    inventory.add(Product("SKU-107", "Webcam", "Electronics", 3, 6))

    print("SET 2 - RETAIL INVENTORY MANAGER")
    print("INVENTORY BY SKU")
    for p in sorted(inventory.products.values()):
        print(f"{p.sku}: {p.name:<12} {p.quantity:>2} units")

    print("\nSORTED BY CATEGORY, STOCK AND NAME")
    ordered = sorted(inventory.products.values(),
                     key=lambda p: (p.category, -p.quantity, p.name))
    for p in ordered:
        print(f"{p.category:<12} | {p.quantity:>2} | {p.name}")

    print("\nLOW-STOCK PRODUCTS")
    for p in sorted(inventory.low_stock()):
        print(f"{p.sku}: {p.name} ({p.quantity}/{p.reorder_level})")

    print("\nRECENT STOCK MOVEMENTS")
    for movement in inventory.activity:
        print(movement)

    products: Repository[Product] = Repository()
    suppliers: Repository[Supplier] = Repository()
    for p in inventory.products.values():
        products.add(p.sku, p)
    suppliers.add("SUP-01", Supplier("SUP-01", "North Star Supplies"))
    print(f"\nProduct repository count: {len(products.all())}")
    print("Supplier:", suppliers.get("SUP-01").name)
    print("Product comparison:", sample[0] < sample[1])

    print("\nINTEGER IDENTITY")
    a, b = 256, 256
    c, d = int("1000"), int("1000")
    print(f"256:  equal={a == b}, identical={a is b}")
    print(f"1000: equal={c == d}, identical={c is d}")
    print("Use == to compare numeric values.")


if __name__ == "__main__":
    main()
