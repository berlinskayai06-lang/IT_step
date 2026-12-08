# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово. Приклад вибору випадкового слова
#
#
# import random
#
# words = [
#     "apple",
#     "grape",
#     "lemon",
#     "peach",
#     "mango",
#     "melon",
# ]
#
# secret_word = random.choice(words)
#
# while True:
#     guess = input("Enter a word: ")
#
#     if guess == "END":
#         print("Secret word:", secret_word)
#         break
#
#     if len(guess) != 5:
#         print("The word must contain 5 letters!")
#         continue
#
#     if guess == secret_word:
#         print("Congratulations! You guessed the word!")
#         break
#
#     correct = 0
#     wrong_position = 0
#
#     remaining = list(secret_word)
#
#     for i in range(5):
#         if guess[i] == secret_word[i]:
#             correct += 1
#             remaining.remove(guess[i])
#
#     for i in range(5):
#         if guess[i] != secret_word[i]:
#             if guess[i] in remaining:
#                 wrong_position += 1
#                 remaining.remove(guess[i])
#
#     print("Correct letters in the correct position:", correct)
#     print("Correct letters in the wrong position:", wrong_position)