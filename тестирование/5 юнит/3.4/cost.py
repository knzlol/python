import tkinter as tk
from tkinter import messagebox


def calculate_trip_cost(fuel_consumption_per_100km: float, distance_km: float, fuel_price: float) -> float:
    if fuel_consumption_per_100km < 0 or distance_km < 0 or fuel_price < 0:
        raise ValueError("Входные параметры не могут быть отрицательными")
    return 2 * fuel_consumption_per_100km / 100 * distance_km * fuel_price


class TripCostApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Стоимость поездки на дачу")
        self.root.geometry("380x230")
        self.root.resizable(False, False)

        tk.Label(root, text="Расстояние до дачи (км):").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.distance_entry = tk.Entry(root, width=20)
        self.distance_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(root, text="Расход на 100 км (л):").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.consumption_entry = tk.Entry(root, width=20)
        self.consumption_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(root, text="Цена 1 литра бензина (руб.):").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.price_entry = tk.Entry(root, width=20)
        self.price_entry.grid(row=2, column=1, padx=10, pady=10)

        tk.Button(root, text="Рассчитать", command=self.calculate).grid(row=3, column=0, columnspan=2, pady=12)

        self.result_label = tk.Label(root, text="Стоимость поездки: —", font=("Arial", 10, "bold"))
        self.result_label.grid(row=4, column=0, columnspan=2, pady=5)

    def calculate(self):
        try:
            distance = float(self.distance_entry.get().replace(",", "."))
            consumption = float(self.consumption_entry.get().replace(",", "."))
            price = float(self.price_entry.get().replace(",", "."))

            cost = calculate_trip_cost(consumption, distance, price)
            self.result_label.config(text=f"Стоимость поездки: {cost:.2f} руб.")
        except ValueError as err:
            messagebox.showerror("Ошибка ввода", f"Проверьте введённые данные.\n{err}")


def main():
    root = tk.Tk()
    app = TripCostApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
