def aggregate(func, *args, **kwargs):
    return func(*args, **kwargs)


def main():
    cases = [
        (sum, ([1, 2, 3],), {}, 6),
        (max, ([],), {"default": 0}, 0),
        (pow, (2, 3), {}, 8),
        (sorted, ([2, 1, 3],), {"reverse": True}, [3, 2, 1]),
        (list, (), {}, []),
        (None, (), {}, TypeError),
        (int, ("abc",), {}, ValueError),
    ]
    for func, args, kwargs, expected in cases:
        try:
            actual = aggregate(func, *args, **kwargs)
        except (ValueError, TypeError) as error:
            actual = type(error)
        assert actual == expected
        print(getattr(func, "__name__", func), args, kwargs, "→", actual)


if __name__ == "__main__":
    raise SystemExit(main())
