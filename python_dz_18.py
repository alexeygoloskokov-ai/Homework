# Python ДЗ №18. Работа со строками

import re


# Задание 1
# Удалить из строки первое и последнее вхождение буквы h,
# а также все символы между ними
def remove_between_h(s):
    first = s.find('h')
    last = s.rfind('h')
    if first == -1 or last == -1 or first == last:
        return s
    return s[:first] + s[last + 1:]


# Задание 2
# Развернуть последовательность символов, заключенную между
# первым и последним появлением буквы h
def reverse_between_h(s):
    first = s.find('h')
    last = s.rfind('h')
    if first == -1 or last == -1 or first == last:
        return s
    middle = s[first + 1:last]
    return s[:first + 1] + middle[::-1] + s[last:]


# Задание 3
# Найти в строке указанную подстроку и заменить ее на новую
def replace_substring(s, old, new):
    return s.replace(old, new)


# Задание 4
# Найти количество слов, начинающихся с буквы 'е'
def count_words_starting_with_e(text):
    words = re.split(r'\s+', text.strip())
    count = 0
    for word in words:
        cleaned = word.strip('.,!?;:"\'()')
        if cleaned and cleaned[0].lower() == 'е':
            count += 1
    return count


if __name__ == "__main__":
    print("--- Задание 1 ---")
    s1 = input("Введите строку: ")
    print(remove_between_h(s1))

    print("\n--- Задание 2 ---")
    s2 = input("Введите строку: ")
    print(reverse_between_h(s2))

    print("\n--- Задание 3 ---")
    s3 = input("Строка: ")
    old_sub = input("Ее заменяемая подстрока: ")
    new_sub = input("Новая подстрока: ")
    print(replace_substring(s3, old_sub, new_sub))

    print("\n--- Задание 4 ---")
    text4 = ("Ежевику для ежат\n"
             "Принесли два ежа.\n"
             "Ежевику еле-еле\n"
             "Ежата возле ели съели.")
    print(text4)
    print("Количество слов:", count_words_starting_with_e(text4))
