# def debug_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Вызов функции:", func.__name__)
#         print("аргумент:",args,kwargs)
#         result = func(*args, **kwargs)
#         print("результат", result)
#         return result
#     return wrapper

# @debug_decorator
# def add_numbers(x, y):
#     return x + y



# def count_calls(func):
#     num_calls = 0
#     def wrapper (*args, **kwargs):
#         nonlocal num_calls
#         num_calls += 1
#         print(f"функция была вызвана{num_calls} раз(а)")
#         return func(*args, **kwargs)
#     return wrapper

# @count_calls
# def my_func():
#     print("привет класс С4511")

###########################################################################

# функции с можеством аргументов

# def summator(*nums):
#     rez = 0
#     for num in nums:
#         rez += num 
#     return rez
# print(summator(1,2,3,4,5,6,7,8,9,10))

###############################################################################

# def intro(**data):
#     print("\nData type of argument:", type(data))

#     for key, value in data.items():
#         print("{} is {}".format(key,value))

# intro(Firstname="ilya", Lastname="pesterev", Age=34, Phone=89287207877)
# intro(Firstname="азамат", Lastname="осман", Email="skywo@mail.ru", Contry="Russia", Age=33, Phone=89997207877)

################################################################################

#игра домовой!

import random
import time

TASK_PULL=[
    "прибрать квартиру",
    "проверить трубы",
    "напугать жильцов",
    "покормить собаку",
]
PLACES_PULL=[101,102,103,104,105]
day = []

#генерация дня!
def generate_day():
    day = []
    place_pull = [PLACES_PULL[random.randint(0, len (PLACES_PULL) - 1)] for i in range(random.randint(3,7))]
    for place in place_pull:
        day.append({place:TASK_PULL[random.randint(0,len(TASK_PULL) - 1)]})
    return day
# отслаживать длительность времени
def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.timer()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"время выполнения:{end_time - start_time} сек.")
        return result
    return wrapper
# логика игры 
def print_day(day):
    for task_and_place in day:
        for place, task in task_and_place,items():
            print(f"задача:{task}, квартира:{place}")
def start_day():
    global day
    if len(day) != 0:
        print("день уже начался!")
        return
    day = generate_day()
def complete_task(place, task):
    global day 
    if {int(place):task} in day:
        day.remove({int(place):task})
        print("задача выполнена!")
    else:
        print("ошибка в напичании задачи или квартиры!")
        print(f"задач осталось {len(day)}")
@timer
def complete_day():
    global day
    if len(day) == 0:
        print("день не начат")
    while len(day) != 0:
        print_day(day)
        place, task = input("Введите через запятую квартиру и задачу:").split(",")
        complete_task(place, task,strip())
        print("день завершен!")
# словарь из команд и методов

methods = {
    "начать день":start_day,
    "выполнить день": complete_day,
    "выход": lambda:exit(0)
}
# спросим пользователя что он хочет сделать?
while True:
    for methods_name in methods.keys():
        print(methods_name)
    chose = input("выберите действие:")
    if chose not in methods.keys():
        continue
    methods[chose]()