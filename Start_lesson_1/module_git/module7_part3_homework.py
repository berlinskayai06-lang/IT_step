#task1
# Напишіть функцію, яка отримує ім’я студента та
# виводить повідомлення:
# «You are welcome, [студент]»
# За замовчуванням, має бути ваше ім’я
#
#
# def welcome_student(name: str = "Alex") -> None:
#     print(f"You are welcome, {name}")
#
#
# welcome_student()
#
# welcome_student("John")


#task2
# Напишіть функцію, яка отримує два числа як
# параметри та тип операції, що з ними можна зробити:
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
# За замовчуванням add

# def calculate(a: float, b: float, operation: str = "add"):
#     if operation == "add":
#         return a + b
#     elif operation == "diff":
#         return a - b
#     elif operation == "mult":
#         return a * b
#     else:
#         print("Error: invalid operation")
#
#
# print(calculate(10, 5))
#
# print(calculate(10, 5, "add"))
#
# print(calculate(10, 5, "diff"))
#
# print(calculate(10, 5, "mult"))
#
# calculate(10, 5, "div")

#task3
# Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
# Виведіть кожному гостю повідомлення:
# «[ім’я], you are invited to [назва свята]»
# Якщо гостей немає, то потрібно вивести No guests

def invite_guests(holiday: str, guests: list = None) -> None:
    if guests is None:
        guests = []

    if not guests:
        print("No guests")
    else:
        for guest in guests:
            print(f"{guest}, you are invited to {holiday}")


invite_guests("Christmas", ["Alex", "John", "Emma"])

invite_guests("Birthday")

invite_guests("New Year", [])