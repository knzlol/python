import itertools
# это генератор комбинаций

alphabet = "информатк"

count = 0


for p in itertools.product(alphabet, repeat=3):
	word = "".join(p)

	if word.count('н') == 1:
		count += 1
		print(word)

print(f"Всего слов: {count}")





import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("информатика")
root.geometry("425x450")

root.wm_attributes("-transparentcolor", "#ff00ff")




zagolovok = tk.Label(
	root, 
	text="Трёхбуквенные слова из букв 'информатк'\nбуква н 1 раз",
	font=("Impact", 15), fg="white", bg="#ff00ff"
	)
zagolovok.pack()

text_box = tk.Text(root, font=("Courier New", 12), fg="white", bg="black", width=40, height=15)
text_box.pack()

scrollbar = tk.Scrollbar(root, command=text_box.yview)

text_box.pack()

alphabet = "информатк"
count = 0

for p in itertools.product(alphabet, repeat=3):
	word = "".join(p)
	if word.count('н') == 1:
		count += 1

		text_box.insert(tk.END, f"{count}. {word}\n")

text_box.config(state=tk.DISABLED)


result = tk.Label(
	root,
	text="Слов: 8\nНа н: ник\nВ середине: инк\nВ конце: ион, тон, кан, мин, тин",
	font=("Arial", 15)
)

result.pack()

root.mainloop()
