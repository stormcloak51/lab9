def add_item(inventory: dict[str, int], name: str, quantity: int):
    """Добавляет товар в инвентарь или увеличивает его количество"""
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    inventory[name] = inventory.get(name, 0) + quantity


def update_quantity(inventory: dict[str, int], name: str, quantity: int):
    """Обновляет количество существующего товара в инвентаре."""
    if name not in inventory:
        raise KeyError(f"Товар '{name}' не найден")
    if quantity < 0:
        raise ValueError("Количество должно быть положительным")
    inventory[name] = quantity


def remove_item(inventory: dict[str, int], name: str):
    """Удаляет товар из инвентаря."""
    if name not in inventory:
        raise KeyError(f"Товар '{name}' не найден")
    del inventory[name]


stock: dict[str, int] = {}
add_item(stock, "Ноутбук", 5)
add_item(stock, "Мышь", 12)
update_quantity(stock, "Ноутбук", 8)
remove_item(stock, "Мышь")
print("Текущий инвентарь:", stock)
