def fibonacci():
    """Бесконечный генератор чисел Фибоначчи."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib_gen = fibonacci()
first_ten = [next(fib_gen) for _ in range(10)]
print("Первые 10 чисел Фибоначчи:", *first_ten)
