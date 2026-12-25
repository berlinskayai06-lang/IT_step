# #task1
# Напишіть функцію, яка формує короткий опис товару
# для інтернет-магазину.
# Параметри:
# ● str – назва товару
# ● float – ціна товару
# ● str – валюта, за замовчуванням грн
# ● bool – чи є в наявності, за замовчуванням True
# Скористайтесь кодом функції щоб вивести таку
# інформацію:
# ● ноутбук 25_000 грн, є в наявності
# ○ використати значення за замовчуванням
# ○ вказати валюту та наявність товару явно як
# параметри функції(позиційні параметри)
# ○ вказати всі 4 параметри функції як іменні в
# довільному порядку
# ● лампа 21.50 usd немає в наявності
# ○ вказати валюту та наявність товару явно як
# параметри функції(позиційні параметри)
# ○ вказати всі 4 параметри функції як іменні в
# довільному порядку


# def describe_product(
#     name: str,
#     price: float,
#     currency: str = "грн",
#     available: bool = True,
# ) -> None:
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
#
# describe_product("ноутбук", 25_000)
#
# describe_product("ноутбук", 25_000, "грн", True)
#
# describe_product(
#     available=True,
#     currency="грн",
#     name="ноутбук",
#     price=25_000
# )
#
#
# describe_product("лампа", 21.50, "usd", False)
#
#
# describe_product(
#     price=21.50,
#     available=False,
#     name="лампа",
#     currency="usd"
# )

#task2
# Напишіть функцію для оформлення замовлення в
# кав'ярні.
# Параметри:
# ● str – назва напою
# ● str – розмір, один з малий, середній великий
# ● str – вид молока(звичайне, вівсяне, мигдальне) або
# без молока, за замовчуванням без молока
# ● int – кількість ложок цукру, якщо 0 то пишіть без
# цукру, інакше {num} ложок цукру
# ● bool – з собою чи в закладі, за замовчуванням False
# Приклади результату:
# Лате
# середній розмір
# вівсяне молоко, 2 ложки цукру
# з собою
# Капучино
# великий розмір
# без молока, без цукру
# в закладі

# def coffee_order(
#     drink: str,
#     size: str,
#     milk: str = "no milk",
#     sugar: int = 0,
#     takeaway: bool = False,
# ) -> None:
#     print(drink)
#     print(f"{size} size")
#
#     if sugar == 0:
#         print(f"{milk}, no sugar")
#     else:
#         print(f"{milk}, {sugar} spoons of sugar")
#
#     if takeaway:
#         print("Takeaway")
#     else:
#         print("Dine in")
#
#
# # Latte order
# coffee_order("Latte", "medium", "oat milk", 2, True)
#
# print()
#
# # Cappuccino order
# coffee_order("Cappuccino", "large")


#task3
# Напишіть функцію, яка повертає список речей для
# подорожі.
# Параметри:
# ● int – кількість днів
# ● str – пора року, за замовчуванням літо
# ● list – список необхідних речей, за замовчуванням
# паспорт, зарядка, гроші
# ● list – список додаткових речей, за замовчуванням
# порожній список
# Результат: список з усіма необхідними речами
# Логіка:
# ● мають бути усі необхідні речі
# ● якщо надворі літо, взяти сонцезахисний крем та
# окуляри
# ● якщо надворі зима, взяти шапку та рукавиці
# ● якщо надворі осінь, взяти дощовик
# ● якщо поїздка більше ніж на тиждень, взяти
# додатковий одяг
# ● якщо ще немає, додати додаткові речі
# Відтестуйте цю функцію з різними наборами
# параметрів та переконайтесь що вона не змінює списки
# які ви передаєте як параметри
# Завдання 4
# Напишіть функцію яка показує та речі які ви забули
# взяти в подорож
# Параметри:
# ● list – список потрібних речей
# ● list – список речей які вже спаковані, за
# замовчуванням порожній
# Функція повинна показати ті речі які ще не спаковані
# для подорожі, або фразу `Все готово`, якщо всі речі
# спаковані

#
# def packing_list(
#     days: int,
#     season: str = "summer",
#     essentials: list = None,
#     extras: list = None,
# ) -> list:
#     if essentials is None:
#         essentials = ["passport", "charger", "money"]
#
#     if extras is None:
#         extras = []
#
#     items = essentials.copy()
#
#     if season == "summer":
#         items.extend(["sunscreen", "sunglasses"])
#     elif season == "winter":
#         items.extend(["hat", "gloves"])
#     elif season == "autumn":
#         items.append("raincoat")
#
#     if days > 7:
#         items.append("extra clothes")
#
#     for item in extras:
#         if item not in items:
#             items.append(item)
#
#     return items

#task4
# Напишіть функцію яка показує та речі які ви забули
# взяти в подорож
# Параметри:
# ● list – список потрібних речей
# ● list – список речей які вже спаковані, за
# замовчуванням порожній
# Функція повинна показати ті речі які ще не спаковані
# для подорожі, або фразу `Все готово`, якщо всі речі
# спаковані

# def check_packing(
#     required: list,
#     packed: list = None,
# ) -> None:
#     if packed is None:
#         packed = []
#
#     missing = []
#
#     for item in required:
#         if item not in packed:
#             missing.append(item)
#
#     if missing:
#         print("Missing items:")
#
#         for item in missing:
#             print(item)
#     else:
#         print("Everything is ready")


#task5
# Використовуючи функції із завдань 3 та 4 напишіть
# таку програму.
# Спочатку користувача запитують про подорож
# ● кількість днів
# ● пору року
# ● чи бажає вказати список необхідних речей, якщо так
# то просите ввести цей список, інакше
# використовуєте той що за замовчуванням
# Після цього використовуєте функцію із завдання 3 і
# показуєте користувачу із запитанням, чи бажаєте ще щось
# взяти
# Якщо так, то просите ввести додаткові речі і заново
# формуєте список усіх речей для подорожі
# Після цього питаєте які речі вже спаковані і
# попереджаєте які речі забути спакувати(функція із
# завдання 4)
# Для цього завдання напишіть допоміжні функції
# ● отримати список від користувача
# ● отримати позитивну відповіть від користувача(якщо
# введено так, т, yes або y то вважати це за True, інакше
# False)
# ● main – головна функція без параметрів яка виконує
# основний код

# Task 3
def packing_list(
    days: int,
    season: str = "summer",
    essentials: list = None,
    extras: list = None,
) -> list:
    if essentials is None:
        essentials = ["passport", "charger", "money"]

    if extras is None:
        extras = []

    items = essentials.copy()

    if season == "summer":
        items.extend(["sunscreen", "sunglasses"])
    elif season == "winter":
        items.extend(["hat", "gloves"])
    elif season == "autumn":
        items.append("raincoat")

    if days > 7:
        items.append("extra clothes")

    for item in extras:
        if item not in items:
            items.append(item)

    return items


# Task 4
def check_packing(
    required: list,
    packed: list = None,
) -> None:
    if packed is None:
        packed = []

    missing = []

    for item in required:
        if item not in packed:
            missing.append(item)

    if missing:
        print("Missing items:")

        for item in missing:
            print(item)
    else:
        print("Everything is ready")


# Task 5
def get_list(message: str) -> list:
    user_input = input(message)
    items = []

    for item in user_input.split(","):
        item = item.strip().lower()

        if item:
            items.append(item)

    return items


def get_confirmation(message: str) -> bool:
    answer = input(message).strip().lower()

    return answer in ["так", "т", "yes", "y"]


def main() -> None:
    days = int(input("How many days is your trip? "))
    season = input("Enter season: ").strip().lower()

    essentials = None
    extras = None

    if get_confirmation("Do you want a custom essentials list? "):
        essentials = get_list("Enter essential items separated by commas: ")

    required = packing_list(days, season, essentials)

    print("Your packing list:", required)

    if get_confirmation("Do you want to take anything else? "):
        extras = get_list("Enter extra items separated by commas: ")
        required = packing_list(days, season, essentials, extras)

    print("Your final packing list:", required)

    packed = get_list("Enter already packed items separated by commas: ")

    check_packing(required, packed)


main()