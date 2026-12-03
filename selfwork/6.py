from itertools import islice


def prime_generator():
    """Бесконечный генератор простых чисел"""
    num = 2
    while True:
        is_prime = True
        for divisor in range(2, int(num**0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1


prime_gen = prime_generator()
first_20 = [next(prime_gen) for _ in range(20)]
print("Первые 20 простых чисел:", *first_20)
