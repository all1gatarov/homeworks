'''
# 1. Пользователь вводит с клавиатуры два числа. 
# Нужно посчитать отдельно сумму четных, нечет-
# ных и чисел, кратных 9 в указанном диапазоне, а 
# также среднеарифметическое каждой группы.

num1 = int(input("Введите число 1: "))
num2 = int(input("Введите число 2: "))

sum_even = 0
count_even = 0
sum_odd = 0
count_odd = 0
sum_9 = 0
count_9 = 0

for i in range(num1, num2 + 1):
    if i % 9 == 0:
        sum_9 += i
        count_9 += 1    
    elif i % 2 == 0:
        sum_even += i
        count_even += 1
    elif i % 2 != 0:
        sum_odd += i
        count_odd += 1

        
print("Сумма четных чисел:", sum_even)
print("Среднеарифметическое четных чисел:", sum_even / count_even)
print("Сумма нечетных чисел:", sum_odd)
print("Среднеарифметическое нечетных чисел:", sum_odd / count_odd)
print("Сумма чисел, кратных 9:", sum_9)
print("Среднеарифметическое чисел, кратных 9:", sum_9 / count_9)

# 2. Пользователь вводит с клавиатуры длину линии и 
# символ для заполнения линии. Нужно отобразить 
# на экране вертикальную линию из введенного 
# символа, указанной длины.

a = int(input("Введите длину линии: "))
b = input("Введите символ для заполнения линии: ")

for i in range(a):
    print(b)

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