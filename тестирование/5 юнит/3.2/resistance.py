def parallel_resistance(r1: float, r2: float) -> float:
    if r1 <= 0 or r2 <= 0:
        raise ValueError("Сопротивления должны быть положительными числами")
    return (r1 * r2) / (r1 + r2)


def main():
    print("Расчёт сопротивления двух параллельно соединённых резисторов")
    try:
        r1 = float(input("Введите сопротивление R1 (Ом): "))
        r2 = float(input("Введите сопротивление R2 (Ом): "))
        total = parallel_resistance(r1, r2)
        print(f"Общее сопротивление: {total:.4f} Ом")
    except ValueError as err:
        print(f"Ошибка: {err}")


if __name__ == "__main__":
    main()
