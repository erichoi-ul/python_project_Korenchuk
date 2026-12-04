#Напиши функцию filterWords(s), которая оставляет только слова, содержащие более трёх символов.
#Примеры:
#"I love programming in Python" → "love programming Python"
#"cat is cute" → "cute"
#"we are students" → "students"

def filterWords(s):
    words = s.split()
    result = []

    for i in words:
        if len(i)>3:
            result.append(i)

    return " ".join(result)

s = input("введите ")
print(filterWords(s))
