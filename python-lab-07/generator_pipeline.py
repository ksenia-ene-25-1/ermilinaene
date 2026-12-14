def read_batches(batches):
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    for value in values:
        if value > threshold:
            yield value


def main():
    stream = above_threshold(read_batches([[18, 22], [], [20, 25, 21]]), 20)
    first, rest = next(stream), list(stream)
    repeated = list(stream)
    assert (first, rest, repeated) == (22, [25, 21], [])
    assert next(above_threshold([18, 20], 20), None) is None
    print(first, rest, repeated)


if __name__ == "__main__":
    main()
