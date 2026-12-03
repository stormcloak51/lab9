from typing import Hashable, TypeVar

# оба дженерика должны быть Hashable,
# т.к они инвертируются, и за все время два типа
# успевают побыть ключами
K = TypeVar("K", bound=Hashable)
V = TypeVar("V", bound=Hashable)


def invert_dict(data: dict[K, V]) -> dict[V, list[K]]:
    """Инвертирует словарь через dict comprehension, сохраняя дубликаты в списках."""
    return {val: [k for k, v in data.items() if v == val] for val in set(data.values())}


grades = {"Иван": 5, "Мария": 4, "Пётр": 5, "Анна": 3, "Олег": 4}
print("Исходный словарь:", grades)
print("Инвертированный словарь:", invert_dict(grades))
