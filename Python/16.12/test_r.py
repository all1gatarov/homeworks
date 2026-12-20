import random_utils

print("Число от 1 до 10:", random_utils.random_number(1, 10))
numbers = random_utils.random_list(5)
print("Исходный список:", numbers)
print("Перемешанный список:", random_utils.shuffle_list(numbers))