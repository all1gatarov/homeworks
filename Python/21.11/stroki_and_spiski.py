'''
#1.

while True:
    try:
        strochka = input("Введите вашу строку: ")
        
        strochka = strochka.lower().replace(" ", "")
        
        if not strochka:
            raise ValueError
        
        stroka = list(strochka)
        
        if stroka == stroka[::-1]:
            print("Это палиндром")
        else:
            print("Строка не является палиндромом")
    except ValueError:
        print("пажалуста введите текст")
    finally:
        print("Проверка завершена!")
        
#2.

while True:
    try:
        text = input("Введите текст: ")
        post_words = input("Введите ваш список зарезервированных слов: ")
            
        if not text:
            raise ValueError
        if not post_words:
            raise ValueError
        
        stroka = post_words.split()
        
        for word in stroka:
            text = text.replace(word, word.upper())
            
        print(text)
    except ValueError:
        print("пажалуста введите хоть что-нибудь")

#3.

while True:
    try:
        text = input("Введите текст: ")
        
        if not text:
            raise ValueError
        
        text = list(text)
        count_sentences = 0
        
        for i in text:
            if i in ".!?":
                count_sentences += 1
        
        print(f"Количество предложений: {count_sentences}")
    except ValueError:
        print("пажалуста введите хоть что-нибудь")
        
#так как я прошлую дз делал с исключениями, мне захотелось побаловаться с ними :D
'''