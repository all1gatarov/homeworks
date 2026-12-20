'''
#1.
def text():
    return "\"Don't let the noise of others' opinions \ndrown out your own inner voice.\" \n\t\t\t\tSteve Jobs"
    
print(text())

#2.
def odd_n():
    n1 = int(input("Введите число 1: "))
    n2 = int(input("Введите число 2: "))
    
    for i in range(n1, n2 + 1):
        if i % 2 != 0:
            print(i, end=" ")
        
odd_n()

#3.
while True:
    def line():
        x = int(input("Введите длину линии: "))
        y = input("Введите символ: ")
        z = input("Направление? (г/в): ")
        
        if z == "г":
            for i in range(x):
                print(y, end="")
            print()
        elif z == "в":
            for i in range(x):
                print(y)
            print()
        else:
            print("введи другую букву.")
    line()

#4.
def n_max(a, b, c, d):
    return max(a, b, c, d)

num = []
for i in range(4):
    n = int(input("Введите число: "))
    num.append(n)
    
print(n_max(*num))

#5.
def summa(a, b):
    
    result = 0
    
    for i in range(a, b + 1):
        result += i
        
    return result

n1 = int(input("Введите верхнюю границу: "))
n2 = int(input("Введите нижнюю границу: "))

print(summa(n1, n2))

#6.
def is_prime (n):
    
    if n <= 2:
        return False
    
    for i in range(2, n):
        if n % i == 0:
            return False
        
    return True

num = int(input("Введите число: "))
print(is_prime(num))

#7.
def lucky_num(n):
    n = str(n)
    
    if len(n) != 6 or not n.isdigit():
        return False
    
    sum1 = 0
    sum2 = 0
    
    for i in n[:3]:
        sum1 += int(i)

    for i in n[3:]:
        sum2 += int(i)
        
    return sum1 == sum2

num = int(input("Введите шестизначное число: "))
print(lucky_num(num))
'''