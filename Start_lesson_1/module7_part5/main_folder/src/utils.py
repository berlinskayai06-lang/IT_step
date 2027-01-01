from src.config import EMPTY


def create_board() -> list[list[str]]:
    """
    Create an empty 3x3 game board.
    Returns:
        list[list[str]]: An empty game board.
    """
    return [[EMPTY] * 3 for _ in range(3)]


def show_board(board: list[list[str]]) -> None:
    """
    Display the current game board in the console.
    Args:
        board: The current game board.
    Returns:
        None
    """
    for row in board:
        print(" | ".join(
            cell if cell != EMPTY else " "
            for cell in row
        ))
        print("-" * 9)