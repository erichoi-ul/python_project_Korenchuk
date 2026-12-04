# Написать функцию, которая переворачивает каждое слово в строке,
# если количество символов в нём чётное. 
# Слова с нечётным количеством символов оставляет без изменений.

def func(s):
    words = s.split()
    result = []

    for i in words:
        if len(i) % 2 == 0:
            result.append(i[::-1])
        else:
            result.append(i)

    return " ".join(result)


s = input("Введите строку: ")
print(func(s))
