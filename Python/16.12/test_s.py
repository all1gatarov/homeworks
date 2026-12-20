import string_utils

text = input("Введите строку: ")
print(f"Верхний регистр: {string_utils.to_upper(text)} \nКоличество символов: {string_utils.count_chars(text)} \nПалиндром: {string_utils.is_palindrome(text)}")