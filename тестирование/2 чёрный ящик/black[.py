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
					print(abs(a - b))
					print()
				case "*":
					b = int(input("Второе число: "))
					if a == 0 or b == 0: print(1, "/ баг")
					else: print(a * b)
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
