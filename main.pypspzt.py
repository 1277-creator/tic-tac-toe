"""
projekt_3.py: Tic Tac Toe
autor: Kuba
"""

def print_board(board):
    print("-" * 13)

    for i in range(0, 9, 3):
        print(f"| {board[i]} | {board[i+1]} | {board[i+2]} |")
        print("-" * 13)


def check_winner(board, player):
    wins = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combo in wins:
        if all(board[i] == player for i in combo):
            return True

    return False


def board_full(board):
    return all(cell in ["X", "O"] for cell in board)


def get_move(board, player):
    while True:
        move = input(f"Player {player}, choose position (1-9): ")

        if not move.isdigit():
            print("Enter a number!")
            continue

        move = int(move)

        if move < 1 or move > 9:
            print("Choose number from 1 to 9!")
            continue

        if board[move - 1] in ["X", "O"]:
            print("Position already taken!")
            continue

        return move - 1


def main():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("Welcome to Tic Tac Toe!")

    while True:
        print_board(board)

        move = get_move(board, current_player)
        board[move] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        if board_full(board):
            print_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"


main()