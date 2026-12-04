# Напиши функцию reverseWords(s), которая переворачивает каждое слово в строке независимо от остальных.
# Примеры:
# "hello world" → "olleh dlrow"
# "Python is cool" → "nohtyP si looc"
# "I love coding" → "I evol gnidoc

def reverseWords(s):
    words = s.split()
    result = []

    for i in words:
        result.append(i[::-1])
    return " ".join(result)

s = input("Введите ")
print(reverseWords(s))
        
