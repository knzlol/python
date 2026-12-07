import math
import tkinter as tk
import threading

global_history = []
history_lock = threading.Lock()

def show_instruction():
    print("\n[Консоль] Доступные операции: +, -, *, /, ** (степень), % (процент)")
    print("[Консоль] Тригонометрия: sin(x), cos(x), tg(x) (ввод в градусах)")
    print("[Консоль] Статистика: ave, min, max, sort (вводить числа через пробел)")
    print("[Консоль] Команды: history (история), exit (выход)")

def safe_eval(expr):
    try:
        expr = expr.replace('^', '**')
        allowed_names = {
            'sin': lambda x: math.sin(math.radians(x)),
            'cos': lambda x: math.cos(math.radians(x)),
            'tg': lambda x: math.tan(math.radians(x)),
            'pi': math.pi,
            'e': math.e
        }
        res = eval(expr, {"__builtins__": None}, allowed_names)
        if isinstance(res, (int, float)):
            return float(res)
        return None
    except ZeroDivisionError:
        return "Ошибка: деление на ноль"
    except Exception:
        return "Ошибка: некорректный ввод"

def calc_stats(command, data_str):
    try:
        nums = [float(x) for x in data_str.split()]
        if not nums:
            return "Ошибка: пустой список"
        if command == "ave":
            return sum(nums) / len(nums)
        elif command == "min":
            return min(nums)
        elif command == "max":
            return max(nums)
        elif command == "sort":
            return sorted(nums)
    except ValueError:
        return "Ошибка: неверный тип данных"

def save_history(record):
    with history_lock:
        global_history.append(record)

def show_history():
    with history_lock:
        if not global_history:
            print("История пуста")
        for item in global_history:
            print(item)

def console_thread_func():
    show_instruction()
    while True:
        try:
            user_input = input("\n[Консоль] Введите выражение или команду: ").strip().lower()
            if user_input == "exit":
                print("Консольный режим завершен. Закройте графическое окно для выхода.")
                break
            elif user_input == "history":
                show_history()
                continue
            elif user_input in ["ave", "min", "max", "sort"]:
                data = input("[Консоль] Введите числа через пробел: ")
                result = calc_stats(user_input, data)
                print(f"[Консоль] Результат: {result}")
                save_history(f"[Консоль] {user_input}({data}) = {result}")
                continue
            
            result = safe_eval(user_input)
            print(f"[Консоль] Результат: {result}")
            save_history(f"[Консоль] {user_input} = {result}")
        except Exception:
            print("[Консоль] Произошла непредвиденная ошибка")

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        
        self.entry = tk.Entry(root, font=("Arial", 14), width=30)
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
        
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '**', '+',
            'sin', 'cos', 'tg', '(',
            ')', 'C', '=', 'hist'
        ]
        
        r, c = 1, 0
        for btn in buttons:
            tk.Button(root, text=btn, width=6, height=2, command=lambda b=btn: self.on_click(b)).grid(row=r, column=c, padx=2, pady=2)
            c += 1
            if c > 3:
                c = 0
                r += 1
                
        tk.Label(root, text="Статистика (через пробел):").grid(row=r, column=0, columnspan=4)
        r += 1
        
        self.stats_entry = tk.Entry(root, font=("Arial", 12), width=30)
        self.stats_entry.grid(row=r, column=0, columnspan=4, padx=10, pady=5)
        r += 1
        
        stats_btns = ['ave', 'min', 'max', 'sort']
        c = 0
        for sb in stats_btns:
            tk.Button(root, text=sb, width=6, height=1, command=lambda b=sb: self.on_stats(b)).grid(row=r, column=c, padx=2, pady=2)
            c += 1

    def on_click(self, char):
        if char == '=':
            self.evaluate_expr()
        elif char == 'C':
            self.entry.delete(0, tk.END)
        elif char == 'hist':
            self.show_hist_dialog()
        elif char in ['sin', 'cos', 'tg']:
            self.entry.insert(tk.END, f"{char}(")
        else:
            self.entry.insert(tk.END, char)

    def evaluate_expr(self):
        expr = self.entry.get().strip().lower()
        try:
            allowed_names = {
                'sin': lambda x: math.sin(math.radians(x)),
                'cos': lambda x: math.cos(math.radians(x)),
                'tg': lambda x: math.tan(math.radians(x)),
                'pi': math.pi,
                'e': math.e
            }
            res = eval(expr, {"__builtins__": None}, allowed_names)
            res_str = str(float(res))
        except ZeroDivisionError:
            res_str = "Ошибка: деление на ноль / Бесконечность"
        except Exception:
            res_str = "Ошибка: некорректный ввод"
            
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, res_str)
        save_history(f"[GUI] {expr} = {res_str}")

    def on_stats(self, op):
        data = self.stats_entry.get().strip()
        try:
            nums = [float(x) for x in data.split()]
            if not nums:
                res = "Ошибка: пустой список"
            elif op == "ave":
                res = str(sum(nums) / len(nums))
            elif op == "min":
                res = str(min(nums))
            elif op == "max":
                res = str(max(nums))
            elif op == "sort":
                res = str(sorted(nums))
        except ValueError:
            res = "Ошибка: неверный тип данных"
            
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, res)
        save_history(f"[GUI] {op}({data}) = {res}")

    def show_hist_dialog(self):
        win = tk.Toplevel(self.root)
        win.title("История")
        txt = tk.Text(win, width=45, height=15)
        txt.pack(padx=10, pady=10)
        with history_lock:
            if not global_history:
                txt.insert(tk.END, "История пуста")
            for item in global_history:
                txt.insert(tk.END, item + "\n")

if __name__ == "__main__":
    console_thread = threading.Thread(target=console_thread_func, daemon=True)
    console_thread.start()
    
    root = tk.Tk()
    app = App(root)
    root.mainloop()
