import re


def make_run_replacer(char, replacement):
    """Создать функцию замены максимальных серий длины не менее двух."""
    if not isinstance(char, str) or len(char) != 1 or not isinstance(replacement, str):
        return None
    pattern = re.compile(re.escape(char) + "{2,}")

    def replace_runs(text):
        if not isinstance(text, str):
            return None
        return pattern.sub(lambda match: replacement, text)

    return replace_runs


def main():
    dash = make_run_replacer("-", ":")
    dot = make_run_replacer(".", "")
    assert dash is not None and dot is not None
    for func, value, expected in [
        (dash, "a---b-c--", "a:b-c:"), (dot, "..a.b...", "a.b"),
        (dash, "-", "-"), (dot, "", ""), (dash, 12, None),
        (dash, "--x----", ":x:"),
    ]:
        actual = func(value)
        assert actual is None if expected is None else actual == expected
        print(repr(value), "→", repr(actual))
    for char, replacement in [("", "x"), ("ab", "."), (1, ""), ("a", 2)]:
        assert make_run_replacer(char, replacement) is None


if __name__ == "__main__":
    main()
