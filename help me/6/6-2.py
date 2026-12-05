# Создайте функцию, которая возвращает сумму двух наименьших положительных чисел 
# с заданным массивом минимум из 4 положительных целых чисел. 
# Числа с плавающей запятой или отрицательные целые числа передаваться не будут.
# Например, когда массив передается как [19, 5, 42, 2, 77], вывод должен быть 7
# [10, 343445353, 3453445, 3453545353453] вывод должен быть 3453455

import random

def sumTwoSmallest(numbers):
    first_min = min(numbers)
    numbers.remove(first_min)
    second_min = min(numbers)
    result = first_min + second_min
    return result

n = random.randint(4, 10)
print("кол-во чисел: ", n)

numbers = []
for i in range(n):
    numbers.append(random.randint(0, 100))
print("список чисел: ", numbers)

print(sumTwoSmallest(numbers))