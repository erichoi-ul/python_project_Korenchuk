# Вариант 15
# Дан  целочисленный  список  размера  N,  
# все  элементы  которого  упорядочены  (по возрастанию или по убыванию). 
# Найти количество различных элементов в данном списке.

import random

n = int(input("Введите размер списка: "))

a = []

# for i in range(n):
#     a.append(int(input("Введите элемент списка: ")))

for i in range(n):
    a.append(random.randint(0, 100))

a.sort()

print("Исходный список: ", a)

count = 0

if n > 0:
    count = 1

    for i in range(1, n):
        if a[i] != a[i - 1]:
            count += 1

print("Количество различных элементов: ", count)