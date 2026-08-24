# Python ДЗ №16. Декораторы


# Задание 1
# Декоратор, который принимает число n и вызывает функцию n раз
def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator


@repeat(3)
def say_hi():
    print("Hi")


# Задание 2
# Декоратор, который умножает результат функции на 2
def double_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result * 2
    return wrapper


@double_result
def add(a, b):
    return a + b


# Задание 3
# Декоратор, который проверяет глобальную переменную is_admin
is_admin = False


def admin_only(func):
    def wrapper(*args, **kwargs):
        if not is_admin:
            print("Доступ запрещен!")
            return
        return func(*args, **kwargs)
    return wrapper


@admin_only
def hello_world():
    print("Hello World")


# Задание 4
# Декоратор, который перед вызовом функции печатает "Начало",
# а после - "Конец"
def start_end(func):
    def wrapper(*args, **kwargs):
        print("Начало")
        result = func(*args, **kwargs)
        print("Конец")
        return result
    return wrapper


@start_end
def greet():
    print("Привет!")


if __name__ == "__main__":
    print("--- Задание 1 ---")
    say_hi()

    print("\n--- Задание 2 ---")
    print(add(a=2, b=3))

    print("\n--- Задание 3 (is_admin = False) ---")
    hello_world()

    is_admin = True
    print("\n--- Задание 3 (is_admin = True) ---")
    hello_world()

    print("\n--- Задание 4 ---")
    greet()
