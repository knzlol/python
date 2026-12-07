import tkinter as tk
from tkinter import messagebox


def calculate_discount(amount):
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("Сумма покупки должна быть числом")
    if amount < 0:
        raise ValueError("Сумма покупки не может быть отрицательной")

    if amount > 1000:
        discount_rate = 0.05
    elif amount > 500:
        discount_rate = 0.03
    else:
        discount_rate = 0.0

    final_price = round(amount * (1 - discount_rate), 2)
    return final_price


def run_gui():
    root = tk.Tk()
    root.title("Калькулятор скидки")
    root.geometry("320x180")

    tk.Label(root, text="Сумма покупки (руб.):").pack(pady=(15, 5))
    entry = tk.Entry(root)
    entry.pack(pady=5)

    result_label = tk.Label(root, text="Итого к оплате: —")
    result_label.pack(pady=10)

    def on_calculate():
        raw_text = entry.get().replace(",", ".").strip()
        try:
            amount = float(raw_text)
        except ValueError:
            amount = raw_text

        try:
            total = calculate_discount(amount)
            result_label.config(text=f"Итого к оплате: {total} руб.")
        except ValueError as exc:
            messagebox.showerror("Ошибка значения", str(exc))
        except TypeError as exc:
            messagebox.showerror("Ошибка типа", str(exc))

    tk.Button(root, text="Рассчитать", command=on_calculate).pack(pady=5)
    root.mainloop()


if __name__ == "__main__":
    run_gui()