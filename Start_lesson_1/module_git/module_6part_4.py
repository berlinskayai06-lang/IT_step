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

text = input("Enter words with space: ").split()

for i in range(len(text)):
    text[i] = "**" + text[i] + "**"

final_text = ", ".join(text)

print(final_text)

