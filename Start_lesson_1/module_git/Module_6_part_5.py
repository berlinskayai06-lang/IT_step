#task_1
# Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”
# Дивись сюди
# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
#
# # має бути
# corrected_names = [
#     "Іванов Петро",
#     "Сидоренко Марія",
#     "Коваленко Андрій",
#     "Михайленко Олена",
# ]
#


# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
#
# corrected_names = []
#
# for name in bad_names:
#     name = " ".join(name.split())
#     name = name.title()
#     corrected_names.append(name)
#
# for name in corrected_names:
#     print(name)


# #task_2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16
# символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896
# Дивись сюди
# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
# # результат
# hidden_passwords = [
#     "1234********3456",
#     "4444********1111",
#     "9999********6666",
#     "5555********8888",
# ]


# bad_passwords = [
#     "1234 5678 9012 3456",
#     " 4444-3333-2222-1111",
#     "abcd efgh ijkl mnop",
#     "000011112222333",
#     "9999-8888-7777-6666",
#     "1111 2222 3333 4444 extra",
#     "5555-6666-7777-8888",
# ]
#
# hidden_passwords = []
#
# for password in bad_passwords:
#
#     password = password.replace(" ", "")
#     password = password.replace("-", "")
#
#     if not password.isdigit():
#         continue
#
#     if len(password) != 16:
#         continue
#
#     hidden_password = password[:4] + "*" * 8 + password[-4:]
#
#     hidden_passwords.append(hidden_password)
#
# for password in hidden_passwords:
#     print(password)

# #task_3
# Створіть систему з роботою даними студентів. Кожен
# студент має: ім’я, прізвище, вік, спеціальність, та список
# оцінок
# Додайте такий функціонал:
# 1. додати нового студента
# 2. переглянути всіх студентів
# 3. знайти студента за прізвищем
# 4. додати оцінку студенту
# 5. показати середній бал студента
# 6. видалити студента
# 7. вихід

#
#
# students = []
#
# while True:
#     print("""
# --- Menu ---
# 1. Add student
# 2. Show all students
# 3. Find student
# 4. Add grade
# 5. Show average grade
# 6. Delete student
# 7. Exit
# """)
#
#     choice = input("Choose an option: ")
#
#     if choice == "1":
#         student = {
#             "name": input("Enter name: ").strip().title(),
#             "surname": input("Enter surname: ").strip().title(),
#             "age": int(input("Enter age: ")),
#             "specialty": input("Enter specialty: "),
#             "grades": []}
#
#         students.append(student)
#         print("Student added")
#
#     elif choice == "2":
#         for student in students:
#             print("Name:", student["name"])
#             print("Surname:", student["surname"])
#             print("Age:", student["age"])
#             print("Specialty:", student["specialty"])
#             print("Grades:", student["grades"])
#
#     elif choice in ["3", "4", "5", "6"]:
#         surname = input("Enter surname: ").strip().title()
#
#         for student in students:
#             if student["surname"] == surname:
#
#                 if choice == "3":
#                     print(student)
#
#                 elif choice == "4":
#                     grade = int(input("Enter grade: "))
#                     student["grades"].append(grade)
#                     print("Grade added")
#
#                 elif choice == "5":
#                     grades = student["grades"]
#
#                     if grades:
#                         print("Average grade:", sum(grades) / len(grades))
#                     else:
#                         print("No grades yet")
#
#                 elif choice == "6":
#                     students.remove(student)
#                     print("Student deleted")
#
#                 break
#         else:
#             print("Student not found")
#
#     elif choice == "7":
#         print("Goodbye!")
#         break
#
#     else:
#         print("Invalid option")


#task_4
# Реалізуйте алгоритм бінарного пошуку.
# У вас є великий список слів відсортованих за
# алфавітом та слово яке треба в ньому знайти.
# Спочатку подивіться в середину списку.
# ● якщо ваше слово знаходиться раніше в списку, то
# далі дивіться в першу половину списку
# ● якщо пізніше – дивіться в другу половину
# Продовжуйте поки або не знайдете слово, або не
# закінчиться сам список
# Список слів
# Слова можна перевіряти яке знаходиться раніше по
# алфавіту, ось так
# if word1 < word2:

#
# words = [
#     "абрикос",
#     "банан",
#     "виноград",
#     "груша",
#     "кавун",
#     "лимон",
#     "мандарин",
#     "персик",
#     "слива",
#     "яблуко",
# ]
#
# search_word = input("Enter a word: ").lower().strip()
#
# left = 0
# right = len(words) - 1
#
# while left <= right:
#
#     middle = (left + right) // 2
#
#     if words[middle] == search_word:
#         print(f"Word found! Index: {middle}")
#         break
#
#     elif search_word < words[middle]:
#         right = middle - 1
#
#     else:
#         left = middle + 1
#
# else:
#     print("Word not found")

#task_5
# Є список з логами веб-сервісу у форматі
# [ІР-адреса] – [дата/час] – “[метод] [URL] [HTTPверсія]” – [статус]
# ● розбийте усі логи на складові чаастини
# ● виведіть унікальні URL адреси на які робились
# запити
# ● скільки було зроблено запитів з методом POST GET
# та DELETE
# ● виведіть ті логи які закінчились помилкою(статус не
# 200 OK)
# Посилання на логи
# logs = [
#     '192.168.1.1 – 2025-06-01T12:00:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.2 – 2025-06-01T12:01:00 – "POST /login HTTP/1.1" – 403 Forbidden',
#     '192.168.1.3 – 2025-06-01T12:02:00 – "DELETE /user/123 HTTP/1.1" – 200 OK',
#     '192.168.1.4 – 2025-06-01T12:03:00 – "GET /about HTTP/1.1" – 404 Not Found',
#     '192.168.1.1 – 2025-06-01T12:04:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.5 – 2025-06-01T12:05:00 – "POST /upload HTTP/1.1" – 500 Internal Server Error',
# ]


logs = [
    '192.168.1.1 – 2025-06-01T12:00:00 – "GET /home HTTP/1.1" – 200 OK',
    '192.168.1.2 – 2025-06-01T12:01:00 – "POST /login HTTP/1.1" – 403 Forbidden',
    '192.168.1.3 – 2025-06-01T12:02:00 – "DELETE /user/123 HTTP/1.1" – 200 OK',
    '192.168.1.4 – 2025-06-01T12:03:00 – "GET /about HTTP/1.1" – 404 Not Found',
    '192.168.1.1 – 2025-06-01T12:04:00 – "GET /home HTTP/1.1" – 200 OK',
    '192.168.1.5 – 2025-06-01T12:05:00 – "POST /upload HTTP/1.1" – 500 Internal Server Error',
]

unique_urls = []
error_logs = []

get_count = 0
post_count = 0
delete_count = 0

for log in logs:
    ip, date, request, status = log.split(" – ")
    method, url, version = request.strip('"').split()

    print(f"IP: {ip}")
    print(f"Date: {date}")
    print(f"Method: {method}")
    print(f"URL: {url}")
    print(f"Version: {version}")
    print(f"Status: {status}")
    print()

    if url not in unique_urls:
        unique_urls.append(url)

    if method == "GET":
        get_count += 1
    elif method == "POST":
        post_count += 1
    elif method == "DELETE":
        delete_count += 1

    if status != "200 OK":
        error_logs.append(log)

print("Unique URLs:")
for url in unique_urls:
    print(url)

print(f"GET: {get_count}")
print(f"POST: {post_count}")
print(f"DELETE: {delete_count}")

print("Error logs:")
for log in error_logs:
    print(log)

