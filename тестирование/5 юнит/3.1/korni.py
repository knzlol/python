import math


def solve_quadratic(a: float, b: float, c: float):
    if a == 0:
        if b == 0:
            raise ValueError("Уравнение не имеет решений или имеет бесконечно много решений")
        return (-c / b,)

    discriminant = b**2 - 4 * a * c
    if discriminant < 0:
        return ()
    if discriminant == 0:
        root = -b / (2 * a)
        return (root,)

    sqrt_d = math.sqrt(discriminant)
    x1 = (-b - sqrt_d) / (2 * a)
    x2 = (-b + sqrt_d) / (2 * a)
    return (x1, x2)


def main():
    print("Решение квадратного уравнения ax^2 + bx + c = 0")
    try:
        a = float(input("Введите a: "))
        b = float(input("Введите b: "))
        c = float(input("Введите c: "))
        roots = solve_quadratic(a, b, c)

        if len(roots) == 0:
            print("Действительных корней нет.")
        elif len(roots) == 1:
            print(f"Один корень: x = {roots[0]:.4f}")
        else:
            print(f"Два корня: x1 = {roots[0]:.4f}, x2 = {roots[1]:.4f}")
    except ValueError as err:
        print(f"Ошибка: {err}")


if __name__ == "__main__":
    main()
