
import math

try:
    a = float(input("Введите первую сторону: "))
    b = float(input("Введите вторую сторону: "))
    c = float(input("Введите третью сторону: "))

    if a <= 0 or b <= 0 or c <= 0:
        print("Ошибка! Стороны должны быть больше нуля.")

    elif a + b <= c or a + c <= b or b + c <= a:
        print("Ошибка! Такого треугольника не существует.")

    else:
        sides = sorted([a, b, c])
        x, y, z = sides

        if abs(x**2 + y**2 - z**2) < 1e-9:
            print("Прямоугольный треугольник")
        elif x**2 + y**2 > z**2:
            print("Остроугольный треугольник")
        else:
            print("Тупоугольный треугольник")

        p = (a + b + c) / 2
        s = math.sqrt(p * (p - a) * (p - b) * (p - c))

        print("Площадь треугольника:", round(s, 2))

except ValueError:
    print("Ошибка! Необходимо вводить числа.")
