'''
#1. В списке целых, заполненном случайными числами 
# вычислить:
# ■ Сумму отрицательных чисел;
# ■ Сумму четных чисел;
# ■ Сумму нечетных чисел;
# ■ Произведение элементов с индексами кратными 3;
# ■ Произведение элементов между минимальным и 
# максимальным элементом;
# ■ Сумму элементов, находящихся между первым и по-
# последним положительными элементами.

import random
from random import randint

numbers = []

for i in range(10):
    numbers.append(randint(-10, 10))
    
negative_sum = 0
even_sum = 0
odd_sum = 0
index_proizvedenie_3 = 1
first_positive = None
last_positive = None

for i in range(len(numbers)):
    number = numbers[i]
    
    if number < 0:
        negative_sum += number
    
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number
    
    if i % 3 == 0:
        index_proizvedenie_3 *= number
    
    if number > 0:
        if first_positive is None:
            first_positive = i
            
        last_positive = i
    
min_index = numbers.index(min(numbers))
max_index = numbers.index(max(numbers))
    
left = min(min_index, max_index)
right = max(min_index, max_index)
    
if right - left > 1:
    proizvedenie = 1

    for i in range(left + 1, right):
        proizvedenie *= numbers[i]
  
if first_positive is None or first_positive == last_positive:
    print()
else:
    middle_sum = 0

    for i in range(first_positive + 1, last_positive):
        middle_sum += numbers[i]
        
print(f"Сумма отрицательных чисел:{negative_sum} \nСумма чётных чисел:{even_sum} \nСумма нечётных чисел:{odd_sum} \nПроизведение чисел с индексами, кратных 3:{index_proizvedenie_3} \nПроизведение между минимумом и максимумом:{proizvedenie} \nСумма меж первыми и последними положительными:{middle_sum}")

# 2. Есть список целых, заполненный случайными числами.
# На основании данных этого массива нужно:
# ■ Создать список целых, содержащий только четные
# числа из первого списка;
# ■ Создать список целых, содержащий только нечетные
# числа из первого списка;
# ■ Создать список целых, содержащий только отрица-
# тельные числа из первого списка;
# ■ Создать список целых, содержащий только положи-
# тельные числа из первого списка.

numbers = []

for i in range(10):
    numbers.append(randint(-10, 10))

even = []
odd = []
negative = []
positive = []

for number in numbers:

    if number % 2 == 0:
        even.append(number)
    else:
        odd.append(number)

    if number < 0:
        negative.append(number)
    elif number > 0:
        positive.append(number)
        
print(f"Чётные числа:{even} \nНечётные числа:{odd} \nОтрицательные числа:{negative} \nПоложительные числа:{positive}")
'''