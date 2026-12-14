import math


def median(*values):
    for value in values:
        if type(value) not in (int, float):
            raise TypeError("Ожидается число")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Ожидается конечное число")
    if not values:
        return None
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return ordered[middle - 1] / 2 + ordered[middle] / 2


def main():
    try:
        values = map(float, input("Числа через пробел: ").split())
        result = median(*values)
    except ValueError as error:
        print("Ошибка:", error)
        return 1
    print("Нет данных" if result is None else result)


if __name__ == "__main__":
    raise SystemExit(main())
