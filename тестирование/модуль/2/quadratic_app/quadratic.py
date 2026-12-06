import math


def solve_quadratic(a, b, c):
    if a == 0:
        raise ValueError("Коэффициент a не должен быть равен 0")

    d = b ** 2 - 4 * a * c

    if d < 0:
        return ()
    if d == 0:
        x = -b / (2 * a)
        return (round(x, 4),)

    sqrt_d = math.sqrt(d)
    x1 = (-b - sqrt_d) / (2 * a)
    x2 = (-b + sqrt_d) / (2 * a)
    roots = sorted([round(x1, 4), round(x2, 4)])
    return tuple(roots)


def main():
    a = float(input("Введите a: "))
    b = float(input("Введите b: "))
    c = float(input("Введите c: "))
    roots = solve_quadratic(a, b, c)
    print("Корни уравнения:", roots)


if __name__ == "__main__":
    main()