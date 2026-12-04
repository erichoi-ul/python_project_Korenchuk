#Напишите функцию uniqueChars, 
#которая принимает строку и возвращает строку, 
#содержащую только уникальные символы в порядке их первого появления (без повторений).
#Пример:
#"abracadabra" -> "abrcd"
#"hello world" -> "helo wrd"

def uniqueChars(s):
    result = ""
    for i in s:
        if i not in result:
            result += i
    return result

s = input("Введите строку: ")
print(uniqueChars(s))
