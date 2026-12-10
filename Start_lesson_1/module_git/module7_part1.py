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
#         else:
#             print("Введіть додатне число!")
#
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)




#task_4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати
#
# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result
#
#
# def get_positive_number(text):
#     while True:
#         number = float(input(text))
#         if number > 0:
#             return number
#
#
# order_price = get_positive_number("Enter the order price: ")
# delivery = calculate_delivery(order_price)
# total = order_price + delivery
#
# print("Delivery cost:", delivery, "UAH")
# print("Total price:", total, "UAH")



#task_5
# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною
# Приклад роботи:
# ● ім’я_функції(7, “*”, True) – горизонтальна лінія з
# семи зірочок
# ● ім’я_функції(5, “|”, False) – вертикальна лінія з 5
# паличок

# def draw_line(length, symbol, is_horizontal):
#     if is_horizontal:
#         print(symbol * length)
#     else:
#         for i in range(length):
#             print(symbol)
#
#
# draw_line(7, "*", True)
# draw_line(5, "|", False)

#task_6
# У кінотеатрі діє акція, при купівлі від 4 квитків
# знижка 10%
# У кінотеатрі також є 2 види квитків:
# ● звичайний – 150 грн
# ● VIP – 250 грн
# Напишіть функцію яка повертає вартість замовлення
# Параметри:
# ● int – кількість квитків
# ● str – тип квитків(звичайний або VIP)
# Результат: float, вартість покупки
# З допомогою цієї функції(та можливо функцій з
# попередніх завдань) напишіть програму
# Програма має такі опції
# 1. показати ціни на квитки
# 2. купити квитки
# 3. вихід
# Користувач обирає варіант з меню поки не натисне
# вихід
# За потреби можете написати додаткові функції

#
# def calculate_price(quantity, ticket_type):
#     if ticket_type == "regular":
#         price = 150
#     else:
#         price = 250
#
#     total = quantity * price
#
#     if quantity >= 4:
#         total = total * 0.9
#
#     return float(total)
#
#
# while True:
#     print("\n1. Show ticket prices\n2. Buy tickets\n3. Exit")
#     choice = input("Choose an option: ")
#
#     if choice == "1":
#         print("Regular ticket: 150 UAH\nVIP ticket: 250 UAH")
#
#     elif choice == "2":
#         quantity = int(input("Enter the number of tickets: "))
#
#         if quantity <= 0:
#             print("Enter a positive number!")
#             continue
#
#         ticket_type = input("Enter ticket type (regular or VIP): ").lower()
#
#         if ticket_type != "regular" and ticket_type != "vip":
#             print("Invalid ticket type!")
#             continue
#
#         total = calculate_price(quantity, ticket_type)
#         print("Total price:", total, "UAH")
#
#     elif choice == "3":
#         print("Goodbye!")
#         break
#
#     else:
#         print("Invalid option!")