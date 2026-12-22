#task_1
# Завдання 1
# Напишіть програму менеджера витрат
# Функціонал:
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне
# число
# 5. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


expenses = []

# Show menu options
def show_options():
    print("\n1. Show all expenses")
    print("2. Add a new expense")
    print("3. Show the largest expense")
    print("4. Show the percentage of expenses above a number")
    print("5. Exit")


# Get a positive number
def get_positive_number():
    while True:
        try:
            number = float(input("Enter a number: "))
            if number > 0:
                return number
            print("The number must be positive!")
        except ValueError:
            print("Enter a valid number!")


# Show all expenses
def show_expenses():
    for expense in expenses:
        print(expense)


# Add a new expense
def add_expense():
    expense = get_positive_number()
    expenses.append(expense)


# Show the largest expense
def show_max_expense():
    if len(expenses) > 0:
        print("Largest expense:", max(expenses))
    else:
        print("The expense list is empty")


# Show the percentage of expenses above a number
def show_percentage():
    if len(expenses) == 0:
        print("The expense list is empty")
        return

    number = get_positive_number()
    count = 0

    for expense in expenses:
        if expense > number:
            count += 1

    percentage = count / len(expenses) * 100
    print("Percentage of expenses:", round(percentage, 2), "%")


# Main program
while True:
    show_options()
    choice = input("Choose an option: ")

    if choice == "1":
        show_expenses()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        show_max_expense()
    elif choice == "4":
        show_percentage()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option!")

