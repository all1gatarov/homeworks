'''
#1.
def min_n(num):
    return num.index(min(num))

list1 = [2, 3, 4, 5, 6, 1]

print(min_n(list1))

#2.
def sort_num(text):
    
    num = list(map(int, text.split()))
    
    for i in range(len(num)):
        for j in range(i + 1, len(num)):
            
            if num[i] > num[j]:
                num[i], num[j] = num[j], num[i]
                
    return " ".join(map(str, num))

n = input("Введите числа (через пробел): ")

print(sort_num(n))
'''