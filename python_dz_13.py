# Задание 1
# Создайте список кортежей [("Иван", 25), ("Мария", 23), ("Петр", 25), ("Анна", 23)]
# Преобразовать его в словарь, где ключ — возраст, значение — список имён людей этого возраста.

people = [("Иван", 25), ("Мария", 23), ("Петр", 25), ("Анна", 23)]

people_by_age = {}
for name, age in people:
    people_by_age.setdefault(age, []).append(name)

print(people_by_age)


# Задание 2
# Дан массив nums = [1,1,1,2,2,3] и число k = 3 (количество элементов для вывода).
# Верните самые частые элементы массива в виде единого списка.

from collections import Counter

nums = [1, 1, 1, 2, 2, 3]
k = 3

counter = Counter(nums)
most_frequent = [item for item, _ in counter.most_common(k)]

print(most_frequent)


# Задание 3
# Даны два словаря, представляющих данные пользователей.
# Объединить оба словаря: если id есть в обоих — использовать данные из dict2.
# Отфильтровать пользователей, у которых возраст (age) меньше 18.
# Вернуть новый словарь с актуальными пользователями.

dict1 = {
    1: {"name": "Иван", "age": 17},
    2: {"name": "Максим", "age": 27},
    3: {"name": "Петр", "age": 30}
}
dict2 = {
    2: {"name": "Мария", "age": 20},
    4: {"name": "Анна", "age": 22}
}

merged_users = {**dict1, **dict2}

actual_users = {user_id: info for user_id, info in merged_users.items() if info["age"] >= 18}

print(actual_users)
