while True:
    try:
        n1 = int(input("Введите число 1: "))
        n2 = int(input("Введите число 2: "))
        print(n1 / n2)
    except ValueError:
        print("Нужно ввести два целых числа")
    except ZeroDivisionError:
        print("На ноль делить нельзя")