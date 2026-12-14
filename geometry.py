import math


def dimension(value):
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Размер должен быть конечным положительным числом")
    return value


def rectangle_area(width, height):
    return dimension(width) * dimension(height)


def triangle_area(base, height):
    return rectangle_area(base, height) / 2


def circle_area(radius):
    return math.pi * dimension(radius) ** 2


def cylinder_areas(radius, height):
    side = 2 * math.pi * dimension(radius) * dimension(height)
    return side, side + 2 * circle_area(radius)


def main():
    figures = {"rectangle": rectangle_area, "triangle": triangle_area,
               "circle": circle_area, "cylinder": cylinder_areas}
    figure = input("Фигура (rectangle, triangle, circle, cylinder): ").strip()
    if figure not in figures:
        print("Неизвестная фигура")
        return 1
    try:
        sizes = [float(input("Первый размер: "))]
        if figure != "circle":
            sizes.append(float(input("Высота: ")))
        result = figures[figure](*sizes)
    except ValueError as error:
        print("Ошибка:", error)
        return 1
    if figure == "cylinder":
        print(f"Боковая: {result[0]:.2f}; полная: {result[1]:.2f}")
    else:
        print(f"Площадь: {result:.2f}")


if __name__ == "__main__":
    raise SystemExit(main())
