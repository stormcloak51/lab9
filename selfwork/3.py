from typing import Iterator, TypeVar

# создаем дженерик T, чтобы функция могла принимать не только числа
T = TypeVar("T")


def batch_generator(arr: list[T], size: int) -> Iterator[list[T]]:
    """Разбивает список arr на подсписки заданного размера size"""
    if size <= 0:
        raise ValueError("Размер пакета должен быть больше 0")
    batch: list[T] = []
    for item in arr:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


numbers = [x for x in range(1, 11)]
for chunk in batch_generator(numbers, 3):
    print(chunk)
