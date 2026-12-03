def intersect_lists(list1: list[int], list2: list[int]) -> list[int]:
    """Возвращает отсортированный список общих элементов без дубликатов."""

    # исопльзуем оператор для пересечения - &
    common = set(list1) & set(list2)
    return sorted(common)


a = [1, 2, 3, 4, 4, 5, 10]
b = [3, 4, 4, 5, 6, 7, 10]
print("Список 1:", a)
print("Список 2:", b)
print("Пересечение (без дубликатов):", intersect_lists(a, b))
