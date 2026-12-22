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
