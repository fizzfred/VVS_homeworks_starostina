def level_1(metod_1, text_1):
    if metod_1 == "upper":
        text_1 = text_1.upper()
    elif metod_1 == "lower":
        text_1 = text_1.lower()
    elif metod_1 == "capitalize":
        text_1 = text_1.capitalize()
    return text_1

def level_2(metod, text, element_1, element_2):
    if metod == "найти":
        result = text.find(element_1)
    elif metod == "заменить":
        result = text.replace(element_1, element_2, 1)
    elif metod == "подсчет":
        result = text.count(element_1)
    return result

def level_3(metod, text):
    if metod == "разделить":
        result = text.split(',')
    else:
        result = ";".join(text)
    return result

def level_4(metod, text):
    if metod == "проверка на число":
        result = text.isdigit()
    elif metod == "проверка на буквы":
        result = text.isalpha()
    elif metod == "убрать пробелы":
        result = text.strip()
    return result

def show_menu():
    print("ДОСТУПНЫЕ УРОВНИ И МЕТОДЫ:")
    print("Уровень 1 - Изменение регистра:")
    print("  • upper - преобразовать в верхний регистр")
    print("  • lower - преобразовать в нижний регистр")
    print("  • capitalize - сделать первую букву заглавной")
    print()
    print("Уровень 2 - Поиск и замена:")
    print("  • найти - найти позицию элемента")
    print("  • заменить - заменить первый найденный элемент")
    print("  • подсчет - подсчитать количество вхождений")
    print()
    print("Уровень 3 - Разделение и объединение:")
    print("  • разделить - разделить строку по запятым")
    print("  • объединить - объединить элементы через точку с запятой")
    print()
    print("Уровень 4 - Проверка и очистка:")
    print("  • проверка на число - проверить, состоит ли строка из цифр")
    print("  • проверка на буквы - проверить, состоит ли строка из букв")
    print("  • убрать пробелы - удалить пробелы в начале и конце")
    print("\nДля выхода введите 'выход'")


while True:
        show_menu()
        
        level = input("\nВыберите уровень (1-4) или 'выход' для завершения: ").strip().lower()
        
        if level == 'выход':
            print("До свидания!")
            break
            
        if level == '1':
            text_1 = input("Введите текст: ")
            metod_1 = input("Выберите метод (upper/lower/capitalize): ").strip().lower()
            result = level_1(metod_1, text_1)
            print(f"Результат: {result}")
            
        elif level == "2":
            text_2 = input("Введите текст: ")
            metod_2 = input("Выберите метод (найти/заменить/подсчет): ").strip().lower()
            element_to_find = input("Выберите элемент для операции: ")
            element_to_replace = ""
            if metod_2 == "заменить":
                element_to_replace = input("Введите замену: ")
            result = level_2(metod_2, text_2, element_to_find, element_to_replace)
            print(f"Результат: {result}")
            
        elif level == "3":
            text_3 = input("Введите текст: ")
            metod_3 = input("Выберите метод (разделить/объединить): ").strip().lower()
            result = level_3(metod_3, text_3)
            print(f"Результат: {result}")
            
        elif level == "4":
            text_4 = input("Введите текст: ")
            metod_4 = input("Выберите метод (проверка на число/проверка на буквы/убрать пробелы): ").strip().lower()
            result = level_4(metod_4, text_4)
            print(f"Результат: {result}")
            
        else:
            print("Неверный выбор уровня! Пожалуйста, выберите от 1 до 4.")
            
    
        input("\nНажмите Enter чтобы продолжить...")
