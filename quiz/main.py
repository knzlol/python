import os
import glob
import random
import string
import tkinter as tk
from tkinter import messagebox
from random import randint


root = tk.Tk()
root.title("")
root.geometry("400x300")

def on_button_click(msg: str, window=root):
    messagebox.showinfo(message=msg, parent=window)
    
def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")

center_window(root, 400, 300)


bg_label = tk.Label(root)
bg_label.place(relwidth=1, relheight=1)


# задания
def zametki():
	window_note = tk.Toplevel(root)
	window_note.title("заметки")
	window_note.geometry("450x450")
	
	center_window(window_note, 450, 450)
	
	zagolovok = tk.Label(window_note, text="введите заголовок заметки", font=("Arial", 10))
	zagolovok.pack(pady=1)
	
	note_entry = tk.Entry(window_note, width=40)
	note_entry.pack()
	
	listik = tk.Label(window_note, text="заметки:						    ")
	listik.pack(pady=3)
	
	box = tk.Listbox(window_note, width=50, height=15)
	box.pack()
	
	for filename in glob.glob("*.txt"):
		clean_name = filename.replace(".txt", "")
		
		box.insert(tk.END, clean_name)
	
	def add():
		text = note_entry.get()
		
		if text: 
			box.insert(tk.END, text)
			filename = f"{text}.txt"
			with open(filename, "w", encoding="utf-8") as f:
				f.write("")
			note_entry.delete(0, tk.END)
		
	def dell():
		selected = box.curselection()
		
		if selected: 
			index = selected[0] 
			filename = box.get(selected[0])
			box.delete(index)
			
			filename += ".txt"
			if os.path.exists(filename): 
				os.remove(filename)
		
	def open_note():
		selected = box.curselection()
		if selected:
			filename = box.get(selected[0])
			filename += ".txt"
		if os.path.exists(filename):
			os.system(f"xdg-open '{filename}'")
		
	
	btn_add = tk.Button(window_note, text="добавить", command=add)
	btn_del = tk.Button(window_note, text="удалить", command=dell)
	btn_open = tk.Button(window_note, text="открыть", command=open_note)
	
	btn_add.pack(pady=1)
	btn_del.pack(pady=2)
	btn_open.pack(pady=2)
	

def pass_gen():
	window_pass = tk.Toplevel(root)
	window_pass.title("генератор случайных паролей")
	window_pass.geometry("450x150")
	
	center_window(window_pass, 450, 150)
	
	dlina_zagolovok = tk.Label(window_pass, text="вы можете ввести длину пароля (по умолчанию 8)")
	dlina_zagolovok.pack()
	
	dlina_enter = tk.Entry(window_pass, width=10)
	dlina_enter.pack()
	
	spec_chars_var = tk.BooleanVar()
	check_spec = tk.Checkbutton(window_pass, text="специальные символы (!@#$%^&*)", variable=spec_chars_var)
	check_spec.pack()
	
	window_var = tk.BooleanVar()
	check_window = tk.Checkbutton(window_pass, text="вывод в окне", variable=window_var)
	check_window.pack()
	
	def gen():
		dlina = dlina_enter.get()
		if dlina: dlina = int(dlina)
		else: dlina = 8
		print("Длина пароля:", dlina)
		
		chars = string.ascii_letters + string.digits

		if spec_chars_var.get():
			chars += "!@#$%^&*"
			
		password_list = random.choices(chars, k=dlina)

		password = "".join(password_list)
		print(password)
		
		if window_var.get(): 
			on_button_click(f"ваш пароль: {password}", window_pass)
	
	btn_gen = tk.Button(window_pass, text="сгенерировать", command=gen)
	btn_gen.pack()
	

def exps():
	window_exps = tk.Toplevel(root)
	window_exps.title("расходы")
	window_exps.geometry("450x450")
	
	center_window(window_exps, 450, 450)
	
	zagolovok = tk.Label(window_exps, text="введите траты и назначение (пример: 1500 - продукты)", wraplength=450)
	zagolovok.pack()
	
	trata = tk.Entry(window_exps, width=20)
	trata.pack()
	
	all_prices = []
	
	def add_trata():
		text = trata.get()
	
		if text:
			words = text.split()

			if words:
				first_word = words[0]

				clean_number = first_word.lower().strip("руб. ")

				if clean_number.isdigit():
					price = int(clean_number)
					all_prices.append(price)

					box_trata.insert(tk.END, text)

					total = sum(all_prices)
					label_total.config(text=f"Всего потрачено: {total} руб.")
				
			trata.delete(0, tk.END)
	
	
	def clear_box():
		box_trata.delete(0, tk.END)
		label_total.config(text=f"Всего потрачено: 0 руб.")
		
	
	btn_add = tk.Button(window_exps, text="добавить", command=add_trata)
	btn_add.pack()
	
	box_trata = tk.Listbox(window_exps, width=50, height=15)
	box_trata.pack()

	label_total = tk.Label(window_exps, text="Всего потрачено: 0 руб.", font=("Arial", 11, "bold"))
	label_total.pack(pady=10)
	
	btn_clear = tk.Button(window_exps, text="очистить", command=clear_box)
	btn_clear.pack()
	
	
def game():
	window_game = tk.Toplevel(root)
	window_game.title('игра "угадай число"')
	
	center_window(window_game, 150, 150)
	
	num = randint(1, 100)
	
	zagolovok = tk.Label(window_game, text="введите число:")
	zagolovok.pack()
	
	num_enter = tk.Entry(window_game, width=10)
	num_enter.pack()
	
	def vvod():
		nonlocal num
		entered = int(num_enter.get())
		
		if entered < num: label_res.config(text="больше")
		if entered > num: label_res.config(text="меньше")
		if entered == num: 
			label_res.config(text="правильно")
			on_button_click(f"вы угадали! число было {num}. загадано следующее число", window_game)
			num = randint(1, 100)
			num_enter.delete(0, tk.END)
		#print(entered)
		#print(num)
		
	label_res = tk.Label(window_game, text="", font=("Arial", 11, "bold"))
	label_res.pack()
	
	btn_enter = tk.Button(window_game, text="ввод", command=vvod)
	btn_enter.pack()
	

def dictionary():
	window_dict = tk.Toplevel(root)
	window_dict.title("словарь")
	window_dict.geometry("450x550")
	
	center_window(window_dict, 450, 550)
	
	dict_list = {}
	
	slovo_txt = tk.Label(window_dict, text="слово")
	slovo_txt.pack()
	
	slovo_entry = tk.Entry(window_dict, width=40)
	slovo_entry.pack()
	
	opredelenie_txt = tk.Label(window_dict, text="определение")
	opredelenie_txt.pack()
	
	opred_entry = tk.Entry(window_dict, width=40)
	opred_entry.pack()
	
	def add_slovo():
		slovo = slovo_entry.get()
		opredelenie = opred_entry.get()

		if slovo and opredelenie: 
			box_ls.insert(tk.END, slovo)
			slovo_entry.delete(0, tk.END)
			opred_entry.delete(0, tk.END)
			
			dict_list[slovo] = opredelenie
			
			# print(slovo, opredelenie)
			# print(dict_list)
			
	def search_slovo():
		zapros = search_entry.get().strip()

		if zapros:
			otvet = zapros + " - " + dict_list.get(zapros, "Такого слова в словаре пока нет")
			on_button_click(otvet, window_dict)

			res.config(text=otvet)

			search_entry.delete(0, tk.END)

		
	
	btn_add = tk.Button(window_dict, text="добавить", command=add_slovo)
	btn_add.pack(pady=5)
	
	box_ls = tk.Listbox(window_dict, width=50, height=15)
	box_ls.pack(pady=5)
	
	search_entry = tk.Entry(window_dict, width=20)
	search_entry.pack()
	
	btn_search = tk.Button(window_dict, text="поиск", command=search_slovo)
	btn_search.pack()
	
	res = tk.Label(window_dict, text="", font=("Arial", 11, "bold"))
	res.pack(pady=10)


# кнопки
btn_notes = tk.Button(root, text="заметки", command=zametki)
btn_pssgen = tk.Button(root, text="генератор паролей", command=pass_gen)
btn_exps = tk.Button(root, text="расходы", command=exps)
btn_game = tk.Button(root, text="игра", command=game)
btn_dict = tk.Button(root, text="словарь", command=dictionary)

btn_notes.pack()
btn_pssgen.pack()
btn_exps.pack()
btn_game.pack()
btn_dict.pack()

root.mainloop()
