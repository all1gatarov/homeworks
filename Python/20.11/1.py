while True:
    try:
        n = int(input("Введите число: "))
        print(n * n)
    except ValueError:
        print("Введите целое число")