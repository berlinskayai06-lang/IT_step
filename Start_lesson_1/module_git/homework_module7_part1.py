#task_1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def show_quote():
#     print("Don't compare yourself with anyone in this world…")
#     print("if you do so, you are insulting yourself.")
#     print("Bill Gates")
#
#
# show_quote()


# #task_2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим


# def show_square(size: int, symbol: str, is_full: bool):
#     for row in range(size):
#         for col in range(size):
#             if is_full or row == 0 or row == size - 1 or col == 0 or col == size - 1:
#                 print(symbol, end=" ")
#             else:
#                 print(" ", end=" ")
#
#         print()
#
#
# show_square(5, "*", True)
#
# print()
#
# show_square(5, "*", False)


#task_3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# # 3. вихід
#
# def show_menu():
#     print("Espresso - 60 UAH")
#     print("Americano - 75 UAH")
#     print("Cappuccino - 90 UAH")
#     print("Latte - 100 UAH")
#
#
# def calculate_cost(quantity, coffee):
#     if coffee == "espresso":
#         return quantity * 60
#     elif coffee == "americano":
#         return quantity * 75
#     elif coffee == "cappuccino":
#         return quantity * 90
#     elif coffee == "latte":
#         return quantity * 100
#     else:
#         return 0
#
#
# while True:
#     print("1. Show menu")
#     print("2. Order coffee")
#     print("3. Exit")
#
#     choice = input("Choose an option: ")
#
#     if choice == "1":
#         show_menu()
#
#     elif choice == "2":
#         coffee = input("Enter coffee name: ").lower()
#         quantity = int(input("Enter quantity: "))
#
#         cost = calculate_cost(quantity, coffee)
#         print("Total cost:", cost, "UAH")
#
#     elif choice == "3":
#         break