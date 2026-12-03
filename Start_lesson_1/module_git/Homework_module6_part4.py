#task_1
# Користувач вводить слова через пропуск а також
# число N. Відсортуйте ці слова в алфавітному порядку та
# виведіть перші N слів з відсортованого списку
#
# words = input("Enter words separated by spaces: ").split()
# n = int(input("Enter N: "))
#
# words.sort()
# print(words[:n])

#task_2
# Користувач вводить слова через пропуск. Добавте до
# кожного слова @gmail.com та виведіть новий список
# слів.
# Виправіть помилку в коді

# words = input("Введіть слова через пробіл: ")  #split
#
# emails = []
#
# for word in words:
#     email = word.append("@gmail.com")   #not append
#     emails.append(email)
#
# for email in range(len(emails)):   #this for index
#     print(email)


# words = input("Enter words separated by spaces: ").split()
# emails = []
#
# for word in words:
#     email = word + "@gmail.com"
#     emails.append(email)
#
# for email in emails:
#     print(email)


#task_3
# Проводиться опитування. Користувачі можуть дати 5
# варіантів відповіді:
# ● негативно
# ● скоріше негативно
# ● нейтрально
# ● скоріше позитивно
# ● позитивно
# Створіть 2 списки: з варіантами відповідями та
# кількостями відповідей на кожен варіант.
# Користувач вводить варіанти відповідей, поки не
# введе END
# Після чого виведіть статистику скільки людей як саме
# відповіли у форматі:
# 10 – негативно
# 27 – скоріше негативно


#
# answers = ["negative", "rather negative", "neutral", "rather positive", "positive"]
# counts = [0] * len(answers)
#
# while True:
#     answer = input("Enter your answer or END: ").lower()
#     if answer == "end":
#         break
#     if answer in answers:
#         index = answers.index(answer)
#         counts[index] += 1
#     else:
#         print("Invalid answer.")
#
# for i in range(len(answers)):
#     print(f"{counts[i]} - {answers[i]}")