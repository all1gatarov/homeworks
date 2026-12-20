import random

def random_number(a, b):
    return random.randint(a, b)

def random_list(size):
    numbers = []
    for i in range(size):
        numbers.append(random_number(1, 100))
    return numbers

def shuffle_list(numbers):
    result = numbers.copy()
    random.shuffle(result)
    return result