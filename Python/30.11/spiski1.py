'''
#1.
n = int(input("Введите число: "))
y = int(input("Введите желательную степень: "))

proizvedenie = 1

for i in range(y):
    proizvedenie *= n
    
print(f"Будет: {proizvedenie}")

#2.
count = 0

for i in range(100, 1000):
    n = str(i)
    
    if n[0] == n[1] or n[0] == n[2] or n[1] == n[2]:
        count += 1
        
print(f"Количество чисел: {count}")

#3.
count = 0

for i in range(100, 10000):
    n = str(i)
    
    if n[0] != n[1] and n[0] != n[2] and n[1] != n[2]:
        
        if len(n) == 3:
            count += 1
            
        elif n[3] != n[0] and n[3] != n[1] and n[3] != n[2]:
            count += 1
        
print(f"Количество чисел: {count}")

#4.
n = input("Введите число: ")

final_number = ""

for i in n:
    if i != "3" and i != "6":
        final_number += i
        
print(f"Получаем число {final_number}")
'''