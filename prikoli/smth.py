import tkinter as tk

variant = 2
score = 10
capacity = 3 * 3
backpack = []
item = "i"

items = [
    {"name": "Винтовка",    "id": "r", "weight": 3, "value": 25},
    {"name": "Пистолет",    "id": "p", "weight": 2, "value": 15},
    {"name": "Боекомплект", "id": "a", "weight": 2, "value": 15},
    {"name": "Аптечка",     "id": "m", "weight": 2, "value": 20},
    {"name": "Ингалятор",   "id": "i", "weight": 1, "value": 5},
    {"name": "Нож",         "id": "k", "weight": 1, "value": 15},
    {"name": "Топор",       "id": "x", "weight": 3, "value": 20},
    {"name": "Оберег",      "id": "t", "weight": 1, "value": 25},
    {"name": "Фляжка",      "id": "f", "weight": 1, "value": 15},
    {"name": "Антидот",     "id": "d", "weight": 1, "value": 10},
    {"name": "Еда",         "id": "s", "weight": 2, "value": 20},
    {"name": "Арбалет",     "id": "c", "weight": 2, "value": 20},
]

def solve_backpack():
	backpack = []
	score = 15
	capacity = 8
	
	items.sort(key=lambda x: x["value"] / x["weight"], reverse=True)

	print("Доступные предметы:")
	for item in items:
		print(item)
	print()

	for item in items:
		if item["id"] == "i": continue
		if capacity >= item["weight"]:
			backpack.extend([item["id"]] * item["weight"])
			capacity -= item["weight"]
			score += item["value"]
			print(f"{item["name"]} добавлен (+{item["value"]} -{item["weight"]})")
	print(f"Очков: 15 (+{score - 15})")
	print()

	sum = 0
	for item in items:
		if item["id"] not in backpack:
			if item["id"] == "i": continue
			print(f"{item["name"]} не добавлен (-{item["weight"]})")
			score -= item["weight"]
			sum += item["weight"]
			
	print(sum, "очков вытчено\n")
			

	while len(backpack) < 8:
		backpack.append(" ")

	full_backpack = ["i"] + backpack
	for idx, item_id in enumerate(full_backpack):
		row, col = divmod(idx, 3)
		grid_buttons[row][col].config(text=f"{item_id}\n{items[idx - 1]["name"]}")

	lbl_result.config(text=f"Итоговые очки: {score}")

	print(f"\nОчков: 15 (+{score + sum - 15} -{sum})")
	print(f"Итоговые очки выживания: {score}")



root = tk.Tk()
root.geometry("350x400")

frame_grid = tk.Frame(root, bd=2, relief="solid")
frame_grid.pack(pady=20)

grid_buttons = []
for r in range(3):
    row_btns = []
    for c in range(3):
        btn = tk.Button(
			frame_grid, text=" ", 
			width=10, height=3, 
			font=("Arial", 12, "bold")
			)
        btn.grid(row=r, column=c, padx=2, pady=2)
        row_btns.append(btn)
    grid_buttons.append(row_btns)

btn_calc = tk.Button(root, 
					 text="Рассчитать укладку",
					 command=solve_backpack,
					 font=("Arial", 11))
btn_calc.pack(pady=10)

lbl_result = tk.Label(root, text="Итоговые очки: -", font=("Arial", 12, "bold"))
lbl_result.pack(pady=10)

root.mainloop()
