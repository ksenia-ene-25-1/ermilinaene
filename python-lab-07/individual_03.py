from inspect import getgeneratorstate


def digits_reversed(number):
    """Выдавать цифры модуля целого числа от младшей к старшей."""
    if not isinstance(number, int) or isinstance(number, bool):
        yield None
        return
    remaining = abs(number)
    while True:
        yield remaining % 10
        remaining //= 10
        if remaining == 0:
            return


def main():
    for number, expected in [(-120, [0, 2, 1]), (0, [0]), (7, [7]),
                             (1002, [2, 0, 0, 1]), (True, [None]), ("12", [None])]:
        stream = digits_reversed(number)
        assert getgeneratorstate(stream) == "GEN_CREATED"
        first = next(stream)
        assert getgeneratorstate(stream) == "GEN_SUSPENDED"
        actual = [first, *stream]
        assert actual == expected and getgeneratorstate(stream) == "GEN_CLOSED"
        assert list(stream) == []
        print(repr(number), "→", actual)


if __name__ == "__main__":
    main()
