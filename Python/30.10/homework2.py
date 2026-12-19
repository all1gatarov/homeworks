'''
#1. Пользователь вводит число. Определить количество 
# цифр в этом числе, посчитать их сумму и среднее ариф-
# метическое. Определить количество нулей в этом числе. 
# Общение с пользователем организовать через меню.

count_digit = 0
sum_digit = 0
count_zero = 0

while True:
    print("1. Вывести число цифр в числе \n2. Вывести сумму цифр в числе \n3. Вывести среднее арифметическое цифр в числе \n4. Вывести количество нулей в числе")
    choice = int(input("Выберите действие: "))
    
    if choice == 1:
        a = int(input("Введите число: "))
        
        for i in str(a):
            count_digit += 1
        
        print("Количество цифр в числе:", count_digit)
    elif choice == 2:
        
        a = int(input("Введите число: "))
        
        for i in str(a):
            sum_digit += int(i)
            
        print("Сумма цифр в числе:", sum_digit)
    elif choice == 3:
        
        a = int(input("Введите число: "))
        
        for i in str(a):
            count_digit += 1
            sum_digit += int(i)
        print("Среднее арифметическое цифр в числе:", sum_digit / count_digit)
    elif choice == 4:
        a = int(input("Введите число: "))
        count_zero = 0
        for i in str(a):
            if i == "0":
                count_zero += 1
        print("Количество нулей в числе:", count_zero)

#2. Написать программу, которая выводит на экран 
# шахматную доску с заданным размером клеточки.


a = int(input("Введите размер клетки: "))
b = int(input("Введите количество клеток по горизонтали: ")) # надеюсь размеры самой доски не повредят
c = int(input("Введите количество клеток по вертикали: "))

for i in range(c):
    for j in range(a):
        for k in range(b):
            if (i + k) % 2 == 0:
                print("*" * a, end="")
            else:
                print("_" * a, end="")
        print()

#3. Написать программу, которая проверяет пользователя 
# на знание таблицы умножения. Программа выводит на 
# экран два числа, пользователь должен ввести их произ-
# ведение. Разработать несколько уровней сложности (от-
# личаются сложностью и количеством вопросов). Вывести 
# пользователю оценку его знаний.

import random


while True:
    score = 0
    sum_score = 0
    
    print("Уровень сложности: \n1. Легкий (3 вопроса) \n2. Средний (5 вопросов) \n3. Сложный (7 вопросов)")
    choice = int(input("Ваш выбор: "))
    
    if choice == 1:
        sum_score = 3
        for i in range(3):
            num1 = random.randint(1, 10)
            num2 = random.randint(1, 10)
            answer = int(input(f"{num1} * {num2} = "))
            
            if answer == num1 * num2:
                score += 1
                print("Правильно!")
            else:
                print("Неправильно!")
    elif choice == 2:
        sum_score = 5
        for i in range(5):
            num1 = random.randint(10, 50)
            num2 = random.randint(10, 50)
            answer = int(input(f"{num1} * {num2} = "))
            
            if answer == num1 * num2:
                score += 1
                print("Правильно!")
            else:
                print("Неправильно!")
    elif choice == 3:
        sum_score = 7
        for i in range(7):
            num1 = random.randint(50, 100)
            num2 = random.randint(50, 100)
            answer = int(input(f"{num1} * {num2} = "))
            
            if answer == num1 * num2:
                score += 1
                print("Правильно!")
            else:
                print("Неправильно!")

    print(f"Ваш результат: {score} из {sum_score}")

#4. Вывести на экран ромб из звездочек.

a = int(input("Введите размер ромба: "))

for i in range(a):
    print(" " * (a - i - 1) + "*" * (2 * i + 1))
for i in range(a - 2, -1, -1):
    print(" " * (a - i - 1) + "*" * (2 * i + 1))
    
# стоит пояснить наверное, как он считает значения.
# вобщем, при вводе числа например 3, он выводит 3 строки в тряугольник,
# затем, в строчке цикла прописывается, что он должен сделать такой же 
# треугольник, но перевернуть его и убрать из него как бы самую длинную строчку
# и по такой же формуле нарисовать его. поитогу получается ромб сюдааааааа
'''