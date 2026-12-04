#Напиши функцию alternateCase(s), 
#которая делает символы строки попеременно строчными и заглавными, начиная с нижнего регистра.
#Пробелы тоже учитываются при определении позиции.
#Примеры:
#"hello" → "hElLo"
#"python code" → "pYtHoN CoDe"
#"abcdef" → "aBcDeF"

def alternateCase(s):
    result = ""

    for i in range(len(s)):
        if i % 2 == 0:
            result += s[i].lower()
        else:
            result += s[i].upper()

    return result

s = input("введите ")
print(alternateCase(s))