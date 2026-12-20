words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}

print(words.get("book"))

if "sun" in words:
    print(words["sun"])
else:
    print("Перевод не найден")