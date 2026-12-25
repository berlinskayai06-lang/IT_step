# from string_utils import remove_punctuation, count_vowels, is_palindrome
#
#
# def analyze_text(text: str) -> None:
#     """Analyzes the given text and displays the results."""
#     text = remove_punctuation(text)
#
#     print("Text without punctuation:", text)
#     print("Number of vowels:", count_vowels(text))
#     print("Is palindrome:", is_palindrome(text))
#
#
# if __name__ == "__main__":
#     text = input("Enter a string: ")
#     analyze_text(text)



#task3
# Встановіть бібліотеку pillow
# pip install pillow
# Скопіюйте собі цей код
# Імпортуйте з нього функцію create_snowflake
# З її допомогою створіть 3 різних зображень
# сніжинок(самі файли з зображенням збережіть в окрему
# папку і теж добавте в пул реквест)

from pathlib import Path
from snowflake import create_snowflake


if __name__ == "__main__":
    Path("images").mkdir(exist_ok=True)

    create_snowflake(
        filename="images/lace.png",
        style="lace",
        radius=250,
        line_width=5,
        color="turquoise",
        background="#102030",
        arms=6,
        rotation=30
    )

    create_snowflake(
        filename="images/star.png",
        style="star",
        radius=200,
        line_width=7,
        color="gold",
        background="midnightblue",
        arms=8,
        rotation=15
    )

    create_snowflake(
        filename="images/plate.png",
        style="plate",
        radius=230,
        line_width=4,
        color="deepskyblue",
        background="white",
        arms=6,
        rotation=45
    )

    print("Three snowflakes created successfully!")