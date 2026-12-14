from functools import wraps
from html import escape


def lowercase(text):
    """Вернуть строку в нижнем регистре."""
    return text.lower() if isinstance(text, str) else None


def in_tag(tag="h1"):
    """Создать декоратор для одного из двух разрешённых тегов."""
    if tag not in ("h1", "div"):
        return None

    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if result is None:
                return None
            return f"<{tag}>{escape(result)}</{tag}>"
        return wrapper
    return decorate


def main():
    heading = in_tag()(lowercase)
    block = in_tag("div")(lowercase)
    for func, text, expected in [
        (heading, "МИР", "<h1>мир</h1>"), (block, "A&B", "<div>a&amp;b</div>"),
        (heading, "", "<h1></h1>"), (block, "<X>", "<div>&lt;x&gt;</div>"),
        (heading, 10, None),
    ]:
        actual = func(text=text)
        assert actual is None if expected is None else actual == expected
        print(repr(text), repr(lowercase(text)), "→", repr(actual))
    assert in_tag("p") is None
    assert heading.__name__ == lowercase.__name__ and heading.__doc__ == lowercase.__doc__
    calls = []

    @in_tag()
    def observed(text):
        calls.append(text)
        return lowercase(text)

    assert observed("A") == "<h1>a</h1>" and calls == ["A"]


if __name__ == "__main__":
    main()
