def debug_decorator(func)
    def wrapper(*args, **kwargs):
        print("Вызов функции:", func.__name__)
        print("аргумент:",args,kwargs)
        result = func(*args, **kwargs)
        print("результат", result)
        return result
    return wrapper

@debug_decorator
def add_numbers(x, y):
    return x + y
