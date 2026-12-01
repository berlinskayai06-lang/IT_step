#task_1
# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір
#
# colors = ["black", "yellow", "blue"]
#
#
# for color in colors:
#     print(color)
#
# for color in colors:     #  colors which starts on b
#     if color.startswith("b"):
#         print(color)
#
# for color in colors:     #  colors where more then 5 letters
#     if len(color) > 5:
#         print(color)
#
# colors.extend(["red", "green", "purple"])  #  add new colors
#
# for i in range(len(colors)):   #  convert to capslock)
#     colors[i] = colors[i].upper()
#
#
# colors.remove("BLUE")
#
# colors.sort()   #  sort list by alphabet
#
# # shows list with numbers
# for i in range(len(colors)):
#     print(f"{i + 1}. {colors[i]}")


#task_2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**

# words = input("Enter words with space: ").split()
#
# for i in range(len(words)):
#     words[i] = "**" + words[i] + "**"
#
# final_text = ", ".join(words)
#
# print(final_text)


#task_3
# Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.
# Виправіть помилку в коді
# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product == products:     #if product in products:
#     price = prices[product]    #index = products.index(product)
#                                #price = prices[index]
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

#
# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product in products:
#
#     index = products.index(product)
#
#     price = prices[index]
#
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")


# #task_4
# На основі попереднього завдання створіть консольну
# програму магазину. Функціонал:
# ● додати товар до кошика
# ● видалити товар з кошика
# ● вивести загальну ціну
# ● очистити кошик
# ● добавити новий товар у магазин
# ● вихід
# Для цього створіть список counts де зберігатимуться
# кількості відповідних товарів у кошику


# products = ["bread", "milk", "cheese", "apples", "coffee"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
# counts = [0, 0, 0, 0, 0]

# while True:
#     print("1. Add product to cart")
#     print("2. Remove product from cart")
#     print("3. Show total price")
#     print("4. Clear cart")
#     print("5. Add new product to store")
#     print("6. Exit")
#
#     choice = input("Choose an option: ")
#
#
#     if choice == "1":
#         product = input("Enter product name: ")
#
#         if product in products:
#             index = products.index(product)
#             counts[index] += 1
#             print("Product added to cart.")
#         else:
#             print("Product not found in the store.")
#
#
#     elif choice == "2":
#         product = input("Enter product name: ")
#
#         if product in products:
#             index = products.index(product)
#
#             if counts[index] > 0:
#                 counts[index] -= 1
#                 print("Product removed from cart.")
#             else:
#                 print("This product is not in your cart.")
#         else:
#             print("Product not found in the store.")
#
#
#     elif choice == "3":
#         total_price = 0
#
#         for i in range(len(products)):
#             total_price += prices[i] * counts[i]
#
#         print(f"Total price: {total_price:.2f} UAH")
#
#
#     elif choice == "4":
#         for i in range(len(counts)):
#             counts[i] = 0
#
#         print("Cart cleared.")
#
#
#     elif choice == "5":
#         product = input("Enter new product name: ")
#
#         if product not in products:
#             price = float(input("Enter product price: "))
#
#             products.append(product)
#             prices.append(price)
#             counts.append(0)
#
#             print("New product added to the store.")
#         else:
#             print("This product already exists.")
#
#
#     elif choice == "6":
#         print("Goodbye!")
#         break
#
#     else:
#         print("Invalid option.")


#task_5
# У героя відомої гри є стати: сила, мудрість, інтелект,
# харизма та спритність.
# Напишіть програму, де користувач буде мати змогу
# підвищити один стат який він сам обере від 5 до 10
# значень випадково. Виведіть нові стати.
# Можете скористатись заготовкою коду
# import random
#
# # назви статів
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
#
# # значення статів, на початку 0
# stats = [0] * len(STAT_NAMES)
#
# # назва стату для підвищення
# chosen_stat = input("\nОберіть характеристику для покращення: ")
#
# # випадкове число від 5 до 10
# bonus = random.randint(5, 10)
#

# Приклад виводу


# import random
#
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
# stats = [0] * len(STAT_NAMES)
#
# for stat in STAT_NAMES:
#     print(stat)
#
# chosen_stat = input("\nChoose a stat to improve: ").capitalize()
# bonus = random.randint(5, 10)
#
# if chosen_stat in STAT_NAMES:
#     index = STAT_NAMES.index(chosen_stat)
#     stats[index] += bonus
#     print(f"{chosen_stat} increased by {bonus}!")
#     for i in range(len(STAT_NAMES)):
#         print(f"{STAT_NAMES[i]}: {stats[i]}")
# else:
#     print("Stat not found.")

#task_6
# Надайте користувачеві можливість використовувати
# скіли. Кожен скіл використовує певну кількість статів.
# Якщо статів недостатньо, виводиться відповідне
# повідомлення
# Реалізуйте такий функціонал:
# ● Подивитися свої стати у форматі назва – число
# ● Збільшити значення стату(попередня задача)
# ● Переглянути список скілів
# ● Переглянути кількість потрібних статів для певного
# скіла.
# ● Застосувати скіл
# Приклад скілів та кількість статів(числа написані в
# тому ж порядку як і в stat_names)
# fireball = [12, 15, 28, 10, 5]
# lightning = [7, 13, 15, 30, 10]
# silence = [23, 10, 12, 7, 18]


# import random
#
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
# stats = [0] * len(STAT_NAMES)
# fireball = [12, 15, 28, 10, 5]
# lightning = [7, 13, 15, 30, 10]
# silence = [23, 10, 12, 7, 18]
# skill_names = ["Fireball", "Lightning", "Silence"]
# skills = [fireball, lightning, silence]
#
# while True:
#     print("\n1. Show stats")
#     print("2. Improve stat")
#     print("3. Show skills")
#     print("4. Show skill requirements")
#     print("5. Use skill")
#     print("6. Exit")
#     choice = input("Choose an option: ")
#
#     if choice == "1":
#         for i in range(len(STAT_NAMES)):
#             print(f"{STAT_NAMES[i]} - {stats[i]}")
#
#     elif choice == "2":
#         chosen_stat = input("Choose a stat: ").capitalize()
#         if chosen_stat in STAT_NAMES:
#             index = STAT_NAMES.index(chosen_stat)
#             bonus = random.randint(5, 10)
#             stats[index] += bonus
#             print(f"{chosen_stat} increased by {bonus}!")
#         else:
#             print("Stat not found.")
#
#     elif choice == "3":
#         for skill in skill_names:
#             print(skill)
#
#     elif choice == "4":
#         chosen_skill = input("Choose a skill: ").capitalize()
#         if chosen_skill in skill_names:
#             index = skill_names.index(chosen_skill)
#             requirements = skills[index]
#             for i in range(len(STAT_NAMES)):
#                 print(f"{STAT_NAMES[i]} - {requirements[i]}")
#         else:
#             print("Skill not found.")
#
#     elif choice == "5":
#         chosen_skill = input("Choose a skill: ").capitalize()
#         if chosen_skill in skill_names:
#             index = skill_names.index(chosen_skill)
#             requirements = skills[index]
#             can_use = True
#             for i in range(len(stats)):
#                 if stats[i] < requirements[i]:
#                     can_use = False
#                     break
#             if can_use:
#                 for i in range(len(stats)):
#                     stats[i] -= requirements[i]
#                 print(f"{chosen_skill} used successfully!")
#             else:
#                 print("Not enough stats!")
#         else:
#             print("Skill not found.")
#
#     elif choice == "6":
#         print("Goodbye!")
#         break
#     else:
#         print("Invalid option.")