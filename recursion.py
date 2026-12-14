from functools import lru_cache


def factorial(number):
    if number < 0:
        raise ValueError("Ожидается неотрицательное число")
    if number == 0:
        return 1
    return number * factorial(number - 1)


def fib_plain(number):
    if number < 2:
        return number
    return fib_plain(number - 1) + fib_plain(number - 2)


@lru_cache(maxsize=None)
def fib_cached(number):
    if number < 2:
        return number
    return fib_cached(number - 1) + fib_cached(number - 2)


def fib_iterative(number):
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous


def main():
    try:
        number = int(input("n от 0 до 20: "))
        if not 0 <= number <= 20:
            raise ValueError("Допустимы числа от 0 до 20")
    except ValueError as error:
        print("Ошибка:", error)
        return 1
    fib_cached.cache_clear()
    answers = [method(number) for method in (fib_plain, fib_cached, fib_iterative)]
    print("Факториал:", factorial(number))
    print("Фибоначчи:", *answers)
    print("Результаты совпали:", len(set(answers)) == 1)
    print("Кеш:", fib_cached.cache_info())


if __name__ == "__main__":
    raise SystemExit(main())
