#task_1
# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази

#
# def message():
#     print("“Don't let the noise of others' opinions\ndrown out your own inner voice.”\nSteve Job")
#
# message()
# message()
# message()


# #task_2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку
# # блок 1
# if order_price >= 1000:
#     result = 0
#
# # блок 2
# return result
#
# # блок 3
# delivery = calculate_delivery(1500)
# print(delivery)
#
# # блок 4
# def calculate_delivery(order_price):
#
# # блок 5
# else:
#     result = 80

#
# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result
#
# delivery = calculate_delivery(1500)
# print(delivery)

# #task_3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач
# Є код, який використовує цю функцію, використайте
# його для перевірки
#
# def get_positive_number(prompt):
#     pass
#
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)
#
# def get_positive_number(prompt):
#     while True:
#         number = float(input(prompt))
#         if number > 0:
#             return number
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)
