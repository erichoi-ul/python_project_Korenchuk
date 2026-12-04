#Вариант 15
# Дан список размера N. 
# Осуществить циклический сдвиг элементов списка влево на одну позицию 
# (при этом AN перейдет в AN-1, AN-1 — в AN-2, . . ., A1 — в AN)

import random

n = int(input("Введите размер списка: "))
a = []

for i in range(n):
    a.append(random.randint(0, 100))

print("Исходный список: ", a)

if n > 0:
    temp = a[0]

    for i in range(0, n - 1):
        a[i] = a[i + 1]

    a[n - 1] = temp

print("Список после сдвига: ", a)