results = []
for x in range(100, 1000):
    if x % 15 == 11 and x % 11 == 9:
        results.append(x)

print("Найденные числа:", results)


import tkinter as tk
from tkinter import messagebox

matrix = [
    [1, 2, 3, 4, 5, 6, 7, 8],
    [8, 7, 6, 5, 4, 3, 2, 1],
    [2, 3, 4, 5, 6, 7, 8, 9],
    [9, 8, 7, 6, 5, 4, 3, 2],
    [1, 3, 5, 7, 9, 7, 6, 7],
    [3, 1, 5, 3, 2, 6, 5, 7],
    [1, 7, 5, 9, 7, 3, 1, 5],
    [9, 6, 3, 5, 1, 7, 3, 2]
]

def sum_by_rows(mat):
    return [sum(row) for row in mat]


def sum_by_cols(mat):
    cols_count = len(mat[0])
    return [sum(mat[r][c] for r in range(len(mat))) for c in range(cols_count)]


def sum_by_rows_even(mat):
    return [sum(x for x in row if x % 2 == 0) for row in mat]


def sum_by_cols_even(mat):
    cols_count = len(mat[0])
    return [sum(mat[r][c] for r in range(len(mat)) if mat[r][c] % 2 == 0) for c in range(cols_count)]


root = tk.Tk()
root.title("Обработка матрицы")


matrix_frame = tk.Frame(root)
matrix_frame.pack(padx=10, pady=10)

for r in range(len(matrix)):
    for c in range(len(matrix[0])):
        lbl = tk.Label(matrix_frame, text=str(matrix[r][c]), width=3, relief="ridge")
        lbl.grid(row=r, column=c, padx=2, pady=2)

output_label = tk.Label(root, text="Результат появится здесь", justify="left", font=("Courier", 10))
output_label.pack(padx=10, pady=10)

def show_res(title, res):
    text = f"{title}:\n" + "\n".join(f"№{i+1}: {val}" for i, val in enumerate(res))
    output_label.config(text=text)

btn_frame = tk.Frame(root)
btn_frame.pack(padx=10, pady=10)

tk.Button(btn_frame, text="Сложение по строкам",
          command=lambda: show_res("Суммы по строкам", sum_by_rows(matrix))).pack(fill="x", pady=2)

tk.Button(btn_frame, text="Сложение по столбцам",
          command=lambda: show_res("Суммы по столбцам", sum_by_cols(matrix))).pack(fill="x", pady=2)

tk.Button(btn_frame, text="Сумма четных по строкам",
          command=lambda: show_res("Суммы четных по строкам", sum_by_rows_even(matrix))).pack(fill="x", pady=2)

tk.Button(btn_frame, text="Сумма четных по столбцам",
          command=lambda: show_res("Суммы четных по столбцам", sum_by_cols_even(matrix))).pack(fill="x", pady=2)

root.mainloop()
