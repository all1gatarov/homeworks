week_day = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

while True:
    try:
        n = int(input("Введите число дня недели: "))
        
        if n < 1 or n > 7:
            raise IndexError
        
        print(week_day[n - 1])
    except ValueError:
        print("Введите номер дня")
    except IndexError:
        print("Нет такого дня")
    finally:
        print("Проверка завершена")