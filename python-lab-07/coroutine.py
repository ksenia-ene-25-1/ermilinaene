from inspect import getgeneratorstate


class ResetStats(Exception):
    """Сигнал сброса накопленных измерений."""


def running_stats(events):
    count, total = 0, 0
    try:
        while True:
            try:
                value = yield count, total
            except ResetStats:
                count, total = 0, 0
                continue
            if value is None:
                return count, total
            count += 1
            total += value
    finally:
        events.append("сеанс завершён")


def main():
    events = []
    stream = running_stats(events)
    print("Создание", getgeneratorstate(stream))
    for label, action, expected in [
        ("next", lambda: next(stream), (0, 0)),
        ("send(5)", lambda: stream.send(5), (1, 5)),
        ("send(-2)", lambda: stream.send(-2), (2, 3)),
        ("throw(ResetStats())", lambda: stream.throw(ResetStats()), (0, 0)),
        ("send(7)", lambda: stream.send(7), (1, 7)),
    ]:
        actual = action()
        assert actual == expected
        print(label, actual, getgeneratorstate(stream))
    try:
        stream.send(None)
    except StopIteration as stop:
        assert stop.value == (1, 7)
        print("send(None)", stop.value, getgeneratorstate(stream))
    else:
        raise AssertionError("Ожидалось завершение")
    assert events == ["сеанс завершён"]
    second = running_stats(events)
    next(second)
    second.send(100)
    second.close()
    assert next(second, "конец") == "конец"
    assert events == ["сеанс завершён"] * 2
    print("close", getgeneratorstate(second), events)


if __name__ == "__main__":
    main()
