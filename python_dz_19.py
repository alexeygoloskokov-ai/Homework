# Python ДЗ №19. Регулярные выражения


# Задание 1
# Найти адрес электронной почты
import re


def find_emails(text):
    pattern = r'[\w.-]+@[\w.-]+\.\w+'
    return re.findall(pattern, text)


if __name__ == "__main__":
    test = ("123456@i.ru, 123_456@ru.name.ru, login@i.ru, логин-1@i.ru, "
             "login.3@i.ru, login.3-67@i.ru, 1login@ru.name.ru")
    print("Тест:")
    print(test)
    print()
    print(find_emails(test))
