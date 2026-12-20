'''
#1.
fruits = {
    "apple": 3,
    "pear": 5
}

print(fruits)

#2.
numbers = {
    "a": 10,
    "b": 20
}

result = numbers["a"] + numbers["b"]

print(result)

#3.
fruits = {
    "apple": 3,
    "pear": 5
}

key = input("Введите ключ: ")

if key in fruits:
    print("Ключ имеется")
else:
    print("Ключа нету...")

#4.
numbers1 = {
    "a": 1,
    "b": 2
}
numbers2 = {
    "b": 3,
    "c": 4
}

for key in numbers2:
    numbers1[key] = numbers2[key]
    
print(numbers1)

#5.
numbers1 = {
    "a": 10,
    "b": 25,
    "c": 7
}

maximum = max(numbers1.values())

for key in numbers1:
    if numbers1[key] == maximum:
        print(f"Ключ: {key}")
'''