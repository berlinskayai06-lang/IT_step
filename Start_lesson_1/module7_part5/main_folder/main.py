from src.config import X, O, EMPTY
from src.utils import create_board, show_board


def make_move(board: list[list[str]]) -> None:
    """
    Allow the player to place a symbol on the board.
    Ask the player for a valid row, column, and symbol.
    Ensure that the selected cell is empty.
    Args:
        board: A 3x3 list representing the game board.
    Returns:
        None
    """
    while True:
        row = input("Enter row (1-3): ")
        col = input("Enter column (1-3): ")

        # Check if the entered position is valid.
        if row not in ["1", "2", "3"] or col not in ["1", "2", "3"]:
            print("Invalid position. Try again.")
            continue

        # Convert user input to zero-based indices.
        row_index = int(row) - 1
        col_index = int(col) - 1

        # Check if the selected cell is occupied.
        if board[row_index][col_index] != EMPTY:
            print("Cell is occupied. Try again.")
            continue

        break

    # Ask the player for a valid symbol.
    while True:
        symbol = input(f"Enter {X} or {O}: ").upper()

        if symbol in [X, O]:
            board[row_index][col_index] = symbol
            return

        print(f"Invalid symbol. Enter {X} or {O}.")


def is_draw(board: list[list[str]]) -> bool:
    """
    Check whether the game board is completely filled.
    Args:
        board: A 3x3 list representing the game board.
    Returns:
        bool: True if no empty cells remain,
        otherwise False.
    """
    for row in board:
        if EMPTY in row:
            return False

    return True


def check_winner(board: list[list[str]]) -> str:
    """
    Check whether a player has won the game.
    Check all rows, columns, and both diagonals.
    Args:
        board: A 3x3 list representing the game board.
    Returns:
        str: The winning symbol or EMPTY.
    """
    for i in range(3):
        # Check horizontal rows.
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]

        # Check vertical columns.
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]

    # Check the diagonal from top-left to bottom-right.
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[1][1]

    # Check the diagonal from top-right to bottom-left.
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[1][1]

    # No winner has been found.
    return EMPTY


def main() -> None:
    """
    Run the main Tic-Tac-Toe game.
    Create the game board and allow players
    to make moves until a player wins or
    the game ends in a draw.
    Returns:
        None
    """
    board = create_board()

    # Continue playing until the game ends.
    while True:
        show_board(board)
        make_move(board)

        winner = check_winner(board)

        # End the game if a player wins.
        if winner != EMPTY:
            show_board(board)
            print(f"Player {winner} wins!")
            break

        # End the game if there are no empty cells.
        if is_draw(board):
            show_board(board)
            print("It's a draw!")
            break


# Run the game only when this file is executed directly.
if __name__ == "__main__":
    main()