# Задание 1
# Дано три словаря: {1: 10, 2: 20}, {3: 30, 4: 40} и {5: 50, 6: 60}.
# Объединить данные словари в один.

dict1 = {1: 10, 2: 20}
dict2 = {3: 30, 4: 40}
dict3 = {5: 50, 6: 60}

merged_dict = {**dict1, **dict2, **dict3}
print(merged_dict)


# Задание 2
# Дан словарь {'emp1': {'name': 'Jhon', 'salary': 7500}, 'emp2': {'name': 'Emma', 'salary': 8000},
# 'emp3': {'name': 'Brad', 'salary': 6500}}. Изменить значение зарплаты Брэда с 6500 до 8500.

employees = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Brad', 'salary': 6500}
}

print(employees['emp3'])
print(employees['emp3']['salary'])

employees['emp3']['salary'] = 8500

for emp_id, info in employees.items():
    print(emp_id)
    print('name :', info['name'])
    print('salary :', info['salary'])


# Задание 3
# Пользователь вводит данные о количестве студентов, их фамилии, имена и балл для каждого.
# Программа должна определить средний балл и вывести фамилии и имена студентов, чей балл выше среднего.

count = int(input('Количество студентов: '))

students = []
for i in range(1, count + 1):
    name = input(f'{i}-й студент: ')
    score = int(input('Балл: '))
    students.append((name, score))

average_score = sum(score for _, score in students) / count

above_average = [name for name, score in students if score > average_score]

print(f'Средний балл: {round(average_score)}. Студенты с баллом выше среднего:')
for name in above_average:
    print(name)
