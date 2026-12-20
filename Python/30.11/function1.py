'''
#1.

def text():
    return "\"Don't compare yourself with anyone in this world... \nif you do so, you are insulting yourself.\" \n\t\t\t\t\t\tBill Gates"
    
print(text())

#2.

def even_n():
    n1 = int(input("Введите число 1: "))
    n2 = int(input("Введите число 2: "))
    
    for i in range(n1, n2 + 1):
        if i % 2 == 0:
            print(i, end=" ")
        
even_n()

#3.
while True:
    def kvadrat():
        x = int(input("Введите длину стороны квадрата: "))
        y = input("Введите символ: ")
        z = input("Квадрат заполненный? (True/False): ")
        
        if z == "True":
            for i in range(x):
                for j in range(x):
                    print(y, end="")
                print()
        else:
            for i in range(x):
                for j in range(x):
                    if i == 0 or i == x - 1 or j == 0 or j == x - 1:
                        print(y, end="")
                    else:
                        print(" ", end="")
                print()
                
    kvadrat()

#4.
def n_min(a, b, c, d, e):
    return min(a, b, c, d, e)

num = []
for i in range(5):
    n = int(input("Введите число: "))
    num.append(n)
    
print(n_min(*num))

#5.
def proizvedenie(a, b):
    
    if a > b:
        a, b = b, a
        
    result = 1
    
    for i in range(a, b + 1):
        result *= i
        
    return result

n1 = int(input("Введите верхнюю границу: "))
n2 = int(input("Введите нижнюю границу: "))

print(proizvedenie(n1, n2))

#6.
def count_digits (n):
    return len(str(n))

num = int(input("Введите число: "))

print(count_digits(num))

#7.
def palindrom_num(n):
    n = str(n)
    
    if n == n[::-1]:
        return True
    else:
        return False

num = int(input("Введите число: "))

print(palindrom_num(num))
'''