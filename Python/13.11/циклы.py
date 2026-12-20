'''
#3. Пользователь вводит с клавиатуры числа. Ес-
# ли число больше нуля нужно вывести надпись 
# «Number is positive», если меньше нуля «Number 
# is negative», если равно нулю «Number is equal to 
# zero». Когда пользователь вводит число 7 про-
# грамма прекращает свою работу и выводит на 
# экран надпись «Good bye!»

while True:
    num = int(input("Введите число: "))
    if num > 0:
        print("Number is positive")
    elif num < 0:
        print("Number is negative")
    elif num == 0:
        print("Number is equal to zero")
    if num == 7:
        print("Good bye!")
        break

#4. Пользователь вводит с клавиатуры числа. Про-
# грамма должна подсчитывать сумму, максимум и 
# минимум, введенных чисел. Когда пользователь 
# вводит число 7 программа прекращает свою ра-
# боту и выводит на экран надпись «Good bye!»

sum_numbers = 0
max_number = 0
min_number = 0

while True:
    num = int(input("Введите число: "))
    if num == 7:
        print("Good bye!")
        break
    sum_numbers += num
    if num > max_number:
        max_number = num
    if min_number == 0 or num < min_number:
        min_number = num

print("Сумма введенных чисел:", sum_numbers)
print("Максимум:", max_number)
print("Минимум:", min_number)
'''