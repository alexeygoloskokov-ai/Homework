# Задание 1
# Создать лямбда-выражение, которое возвращает произведение трех чисел.

multiply = lambda a, b, c: a * b * c

print(multiply(2, 5, 5))


# Задание 2
# Отсортировать список объектов по имени студентов и итоговым оценкам в порядке убывания.

students = [
    {'name': 'Jennifer', 'final': 95},
    {'name': 'David', 'final': 92},
    {'name': 'Nikolas', 'final': 98}
]

sorted_by_name = sorted(students, key=lambda s: s['name'])
sorted_by_final_desc = sorted(students, key=lambda s: s['final'], reverse=True)

print(sorted_by_name)
print(sorted_by_final_desc)


# Задание 3
# Получить минимальную и максимальную итоговую оценку студентов.

max_student = max(students, key=lambda s: s['final'])
min_student = min(students, key=lambda s: s['final'])

print(max_student)
print(min_student)


# Задание 4
# Дан список чисел. Используя lambda-выражение, возведите в квадрат и в куб
# все элементы данного списка.

nums = [3, 5, 7, 3, 9, 5, 7, 2]

squares = list(map(lambda x: x ** 2, nums))
cubes = list(map(lambda x: x ** 3, nums))

print(squares)
print(cubes)
