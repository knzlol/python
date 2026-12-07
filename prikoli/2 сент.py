import tkinter as tk
from tkinter import messagebox

# p = [['x', 'x', 'o'], ['o', 'x', 'x'], ['#', 'x', '#']]

def show_res(p):
	for i in range(3):
		if p[0][i] == p[1][i] == p[2][i] == 'x': return f"да, {i + 1} столбец"
		elif p[0][i] == p[0][i+1] == p[0][i+2] == 'x': return f"да, {i+1} строка"
		elif p[0][0] == p[1][1] == p[2][2] == 'x': return "да, по диагонали"
		elif p[0][2] == p[1][1] == p[2][0] == 'x': return "да, по диагонали"
	return "нет"

def enter_game():
	p = []
	a, b, c = input("1 строка: "), input("2 строка: "), input("3 строка: ")
	p.append(a.split())
	p.append(b.split())
	p.append(c.split())
	
	return p
	

def guests():
	guests = []
	n = 0
	
	while True:
		guest = input("введите имя / enter: ")
		if guest == "": break
		if guest in guests: n = n
		else: n += 1
		guests.append(guest)
	return f"Гости:\n{guests}\nКоличество уникальных имён: {n}"
	

def tictac():
    root = tk.Tk()
    root.title("tic-tac-toe")
    root.geometry("600x600")
    
    current_player = "X"
    moves_count = 0
    board = [[None for _ in range(3)] for _ in range(3)]
    
    def check_winner():
        for i in range(3):
            # Проверка строк: board[i][0], board[i][1], board[i][2]
            if board[i][0]['text'] == board[i][1]['text'] == board[i][2]['text'] != "":
                return True
            # Проверка столбцов: board[0][i], board[1][i], board[2][i]
            if board[0][i]['text'] == board[1][i]['text'] == board[2][i]['text'] != "":
                return True
        # Проверка главной диагонали
        if board[0][0]['text'] == board[1][1]['text'] == board[2][2]['text'] != "":
            return True
        # Проверка побочной диагонали
        if board[0][2]['text'] == board[1][1]['text'] == board[2][0]['text'] != "":
            return True
        return False

    def disable_board():
        for row in range(3):
            for col in range(3):
                board[row][col]['state'] = tk.DISABLED

    def reset_game():
        nonlocal current_player, moves_count
        current_player = "X"
        moves_count = 0
        reset_btn.pack_forget()
        
        for row in range(3):
            for col in range(3):
                board[row][col].config(text="", state=tk.NORMAL)

    def on_click(row, col):
        nonlocal current_player, moves_count
        btn = board[row][col]
        
        if btn['text'] != "":
            return
            
        btn['text'] = current_player
        moves_count += 1
        
        if check_winner():
            disable_board()
            messagebox.showinfo("Конец игры", f"Игрок {current_player} победил!")
            reset_btn.pack(pady=20)
            return
            
        if moves_count == 9:
            disable_board()
            messagebox.showinfo("Конец игры", "Ничья!")
            reset_btn.pack(pady=20)
            return
            
        current_player = "O" if current_player == "X" else "X"

    btn_frame = tk.Frame(root)
    btn_frame.pack(expand=True)

    for row in range(3):
        for col in range(3):
            btn = tk.Button(
                btn_frame, 
                text="", 
                font=("Arial", 24, "bold"), 
                width=5, 
                height=2,
                command=lambda r=row, c=col: on_click(r, c)
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            board[row][col] = btn

    reset_btn = tk.Button(root, text="Начать заново", font=("Arial", 14), command=reset_game)

    root.mainloop()




		

def tasks():
	while True:
		a = int(input("номер задания?: "))
		if a == 0:
			break
		if a == 1:
			p = enter_game()
			print(show_res(p))
		if a == 2:
			print(guests())
		if a == 3:
			tictac()
		
		
tasks()
