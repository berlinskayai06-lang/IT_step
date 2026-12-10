#task_1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку
# Можете скористатись прикладом
# def show_list(items, heading):
#     # ваш код
#     pass
#
#
# # приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")


#
# def show_list(items: list, heading: str) -> None:
#     if not items:
#         print("The list is empty")
#         return
#
#     print(heading)
#
#     for item in items:
#         print(f"    {item}")
#
#
# products = ["Milk", "Bread", "Eggs", "Cheese"]
#
# show_list(products, "Shopping basket")

#task_2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді

# def find_names(names, letter):
#     correct_names = []
#
#     for name in range(len(names)):  #here no need index
#         if name[1] = letter:         # first is 0 and ==
#             correct_names.append(letter)     # name, not letter
#
#     return names       # correct names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names("а", names)    #wrong line
#
# print(filtered_names)

#
# def find_names(names: list[str], letter: str) -> list[str]:
#     correct_names = []
#
#     for name in names:
#         if name[0].lower() == letter.lower():
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
#
# filtered_names = find_names(names, "а")
#
# print(filtered_names)


#task_3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції

# def remove_item(items: list, item: str) -> None:
#     if item in items:
#         items.remove(item)
#
#
# products = ["Milk", "Bread", "Eggs", "Cheese"]
#
# remove_item(products, "Bread")
#
# print(products)


#***if user should choose what have to be delete:
# def remove_item(items: list, item: str) -> None:
#     if item in items:
#         items.remove(item)
#     else:
#         print("Item not found")
#
#
# products = ["Milk", "Bread", "Eggs", "Cheese"]
#
# print(products)
#
# item_to_remove = input("Enter an item to remove: ")
#
# remove_item(products, item_to_remove)
#
# print(products)


#task_4
# Напишіть програму для плейлисту
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● показати плейлист(фактично вже написана в
# завданні 1)
# ● отримати назву пісні від користувача,
# Додаткові вимоги
# ● регістр назви пісні немає значення, можете
# зберігати все малими літерами
# ● якщо треба показати порожній плейлист, то
# виведіть повідомлення що плейлист порожній
# ● якщо користувач хоче додати пісню яка вже є в
# плейлисту, то не додавати а вивести відповідне
# повідомлення
# ● якщо користувач хоче видалити пісню якої
# немає в плейлисту, то вивести повідомлення
# про це
