def lower_keys(data):
    if isinstance(data, list):
        return [lower_keys(item) for item in data]
    if isinstance(data, dict):
        result = {}
        for key, value in data.items():
            if not isinstance(key, str):
                raise ValueError("Ключ должен быть строкой")
            normalized = key.lower()
            if normalized in result:
                raise ValueError("Совпадение ключей: " + normalized)
            result[normalized] = lower_keys(value)
        return result
    return data


def main():
    from copy import deepcopy

    cases = [
        ({}, {}), ({"А": 1}, {"а": 1}),
        ({"A": [{"B": 2}]}, {"a": [{"b": 2}]}),
        ({"X": [None, False, "ABC"]}, {"x": [None, False, "ABC"]}),
        ({"A": {"A": 0}}, {"a": {"a": 0}}),
        ({"A": 1, "a": 2}, ValueError), ({"A": [{1: 2}]}, ValueError),
    ]
    for source, expected in cases:
        snapshot = deepcopy(source)
        try:
            actual = lower_keys(source)
            assert actual is not source
        except ValueError as error:
            actual = type(error)
        assert actual == expected and source == snapshot
        print(source, "→", actual)


if __name__ == "__main__":
    raise SystemExit(main())
