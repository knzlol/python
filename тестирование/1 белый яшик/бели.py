import math


def classify_and_area_by_sides(a: float, b: float, c: float):
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Стороны треугольника должны быть больше 0.")
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Сумма любых двух сторон должна быть больше третьей.")

    if a == b == c:
        kind = "Равносторонний треугольник"
    elif a == b or a == c or b == c:
        kind = "Равнобедренный треугольник"
    else:
        kind = "Разносторонний треугольник"

    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return kind, area


def main():
    try:
        a = float(input("Введите сторону A: ").replace(",", "."))
        b = float(input("Введите сторону B: ").replace(",", "."))
        c = float(input("Введите сторону C: ").replace(",", "."))

        kind, area = classify_and_area_by_sides(a, b, c)
        print(f"Вид: {kind}")
        print(f"Площадь: {area:.4f}")
    except ValueError as e:
        print(f"Ошибка входных данных: {e}")


# main()

def calculator():
	while True:
		try:
			a = int(input("Первое число: "))
			op = input("введите операцию ('+', '-', '*', '/')\n")
			match op:
				case "+":
					b = int(input("Второе число: "))
					print(a + b)
					print()
				case "-":
					b = int(input("Второе число: "))
					print(a - b)
					print()
				case "*":
					b = int(input("Второе число: "))
					print(a * b)
					print()
				case "/":
					b = int(input("Второе число: "))
					if b == 0: print("\ne: деление на 0\n")
					else: 
						print(a / b)
						print()
				case "q": break
				case _: 
					print("\ne: некорректная операция\n")
		except ValueError as e:
			print("\ne: вы ввели не int\n", e)
			print()
			
calculator()
			
					
			
