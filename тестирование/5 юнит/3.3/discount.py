def calculate_discount_price(amount: float) -> float:
    if amount < 0:
        raise ValueError("Сумма покупки не может быть отрицательной")
    if amount > 1000:
        return round(amount * 0.9, 2)
    return round(amount, 2)


def main():
    print("Расчёт стоимости покупки с учётом скидки")
    try:
        amount = float(input("Введите сумму покупки (руб.): "))
        final_price = calculate_discount_price(amount)
        if amount > 1000:
            print(f"Применена скидка 10%. Итого к оплате: {final_price:.2f} руб.")
        else:
            print(f"Скидка не применяется. Итого к оплате: {final_price:.2f} руб.")
    except ValueError as err:
        print(f"Ошибка: {err}")


if __name__ == "__main__":
    main()
