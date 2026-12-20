'''
#1.
def unique_numbers(num):
    return set(num)

nums = list(map(int, input("Введите числа (через пробел): ").split()))

print(unique_numbers(nums))

#2.
def get_mnojestva(set_a, set_b):
    return set_a & set_b

set1 = set(map(int, input("Введите первые числа (через пробел): ").split()))
set2 = set(map(int, input("Введите вторые числа (через пробел): ").split()))

print(get_mnojestva(set1, set2))

#3.
def get_mnojestva(set_a, set_b):
    return set_a | set_b

set1 = set(map(int, input("Введите первые числа (через пробел): ").split()))
set2 = set(map(int, input("Введите вторые числа (через пробел): ").split()))

print(get_mnojestva(set1, set2))

#4
def get_mnojestva(set_a: set, set_b: set):
    return set_a - set_b


set1 = set(map(int, input("Введите первые числа (через пробел): ").split()))
set2 = set(map(int, input("Введите вторые числа (через пробел): ").split()))

print(get_mnojestva(set1, set2))
'''