#task_1
# Для всіх наступних завдань створіть окрему папку з
# кодом та файлом README.md
# Завдання мають бути виконанні з використанням
# функції, до яких прописана документація та анотація
# типів
# Головна функція – main
# Основна частина коду зводиться до запуску функції
# main()
# Дозволяються константи за потреби на початку коду
# У файлі README.md розписати
# ● опис того що робить програма
# ● структура проекту(папки, підпапки та файли з
# коментарями за що кожен відповідає)
# ● як запустити програму
# Завдання 1
# Напишіть гру Хрестики Нулики


def create_board() -> list[list[str]]:
    """
    Create an empty 3x3 game board.

    Returns:
        list[list[str]]: A board containing empty strings.
    """
    return [[""] * 3 for _ in range(3)]


def show_board(board: list[list[str]]) -> None:
    """
    Display the current game board in the console.

    Args:
        board (list[list[str]]): The current game board.

    Returns:
        None
    """
