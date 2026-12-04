# Напиши функцию countVowels(s), которая считает количество гласных букв в строке.
# Будем считать только английские гласные: a, e, i, o, u.
# Примеры:
# "hello world" → 3
# "python" → 1
# "beautiful" → 5
# "AEIOU" → 5

def countVowels(s):
    s = s.lower()
    vowels = "aeiou"
    count = 0

    for i in s:
        if i in vowels:
            count += 1

    return count

s = input("введите ")

print(countVowels(s))