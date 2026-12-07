import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import math


def calculate():
	men = int(entry_men.get())
	women = int(entry_women.get())
	children = int(entry_children.get())

	if men <= 0 or women <= 0 or children <= 0:
		messagebox.showinfo("", "введите значение больше 0")
		return

	max_companies = math.gcd(
		math.gcd(men, women),
		children
	)

	result_text.delete("1.0", tk.END)

	total = 0

	result_text.insert(
		tk.END,
		"Возможные количества компаний:\n"
	)

	for k in range(1, max_companies + 1):
		if men % k == 0 and women % k == 0 and children % k == 0:

			men_per_company = men // k
			women_per_company = women // k
			children_per_company = children // k

			men_groups = (
				math.factorial(men)
				// (
					math.factorial(men_per_company) ** k
					* math.factorial(k)
				)
			)

			women_groups = (
				math.factorial(women)
				// (
					math.factorial(women_per_company) ** k
					* math.factorial(k)
				)
			)

			children_groups = (
				math.factorial(children)
				// (
					math.factorial(children_per_company) ** k
					* math.factorial(k)
				)
			)

			combinations = (
				men_groups
				* women_groups
				* children_groups
				* math.factorial(k) ** 2
			)

			total += combinations

			result_text.insert(
				tk.END,
				f"\n{k} компаний:\n"
				f"  В каждой: {men_per_company} мужчин, "
				f"{women_per_company} девушек, "
				f"{children_per_company} детей\n"
				f"  Способов: {combinations:,}\n"
			)
			
	result_text.insert(
		tk.END,
		f"\nИТОГО: {total:,}\n"
	)



root = tk.Tk()
root.title("Задача на комбинаторику")
root.geometry("380x550")

image = Image.open("choeto.jfif")
image = image.resize((380, 550))
bg_img = ImageTk.PhotoImage(image)

bg_label = tk.Label(root, image=bg_img)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
bg_label.image = bg_img




input_frame = tk.Frame(root)
input_frame.pack(pady=5)


tk.Label(
    input_frame,
    text="Мужчины:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=5)

entry_men = tk.Entry(
    input_frame,
    width=10,
    font=("Arial", 12)
)
entry_men.grid(row=0, column=1)
entry_men.insert(0, "8")


tk.Label(
    input_frame,
    text="Девушки:",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=5)

entry_women = tk.Entry(
    input_frame,
    width=10,
    font=("Arial", 12)
)
entry_women.grid(row=1, column=1)
entry_women.insert(0, "8")


tk.Label(
    input_frame,
    text="Дети:",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=5)

entry_children = tk.Entry(
    input_frame,
    width=10,
    font=("Arial", 12)
)
entry_children.grid(row=2, column=1)
entry_children.insert(0, "8")


calculate_button = tk.Button(
    root,
    text="Рассчитать",
    font=("Arial", 12, "bold"),
    command=calculate
)
calculate_button.pack(pady=15)


result_text = tk.Text(
    root,
    width=45,
    height=20,
    font=("Consolas", 11)
)
result_text.pack(padx=15, pady=5)


calculate()

root.mainloop()
