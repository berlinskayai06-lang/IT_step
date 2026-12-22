def remove_punctuation(text: str) -> str:
    """Removes punctuation marks from a string."""
    for symbol in ",.?!;:":
        text = text.replace(symbol, "")
    return text


def count_vowels(text: str) -> int:
    """Counts the number of vowels in a string."""
    vowels = "aeiouy"
    count = 0

    for char in text.lower():
        if char in vowels:
            count += 1

    return count


def is_palindrome(text: str) -> bool:
    """Checks whether a string is a palindrome."""
    text = remove_punctuation(text)
    text = text.lower().replace(" ", "")
    return text == text[::-1]


if __name__ == "__main__":
    print("Available functions:")
    print("remove_punctuation")
    print("count_vowels")
    print("is_palindrome")

    function = input("Enter the function name: ")
    text = input("Enter a string: ")

    if function == "remove_punctuation":
        print(remove_punctuation(text))

    elif function == "count_vowels":
        print(count_vowels(text))

    elif function == "is_palindrome":
        print(is_palindrome(text))

    else:
        print("Function not found!")