def replace_negatives(data):
    return list(map(lambda value: 0 if value < 0 else value, data))


def replace_by_loop(data):
    result = []
    for value in data:
        if value < 0:
            value = 0
        result.append(value)
    return result


def main():
    cases = [([-2, 0, 5], [0, 0, 5]), ([], []), ([-0.5], [0]),
             ([3, -1, -1, 3], [3, 0, 0, 3]),
             ([-1000000, 0, 1000000], [0, 0, 1000000])]
    for data, expected in cases:
        original = data.copy()
        actual = replace_negatives(data)
        reference = replace_by_loop(data)
        assert actual == expected == reference and data == original
        print(data, "→", actual, "Совпадение с циклом:", actual == reference)


if __name__ == "__main__":
    raise SystemExit(main())
