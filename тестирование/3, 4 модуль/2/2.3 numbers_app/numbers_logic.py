def transform_numbers(m, n):
    if not isinstance(m, int) or not isinstance(n, int) or isinstance(m, bool) or isinstance(n, bool):
        raise TypeError("Числа m и n должны быть целыми")

    if m != n:
        max_val = max(m, n)
        return (max_val, max_val)
    return (0, 0)


def main():
    m = int(input("Введите целое число m: "))
    n = int(input("Введите целое число n: "))
    res_m, res_n = transform_numbers(m, n)
    print(f"Результат: m = {res_m}, n = {res_n}")


if __name__ == "__main__":
    main()