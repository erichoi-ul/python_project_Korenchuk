#Напишите функцию removeDuplicates(s), которая удаляет повторяющиеся символы, 
# оставляя только их последние появления.
#"abracadabra" → "acdbra"
#"hello" → "helo"

def removeDuplicates(s):
    a = ""
    for i in s:
        if i not in a:
            a += i
    return a[::-1]

s = input("введите строку: ")
print(removeDuplicates(s))