# Tic Tac Toe with Minimax Algorithm

import math

def print_board(board):
    print("\n")
    for i in range(3):
        print(" | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("-" * 9)
    print("\n")

def check_winner(board):
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    for pattern in win_patterns:
        a, b, c = pattern
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None

def minimax(board, is_maximizing):
    result = check_winner(board)

    if result == "O":
        return 1
    elif result == "X":
        return -1
    elif result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def computer_move(board):
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"

def play_game():
    board = [" "] * 9

    print("\nPositions:")
    print("1 | 2 | 3")
    print("---------")
    print("4 | 5 | 6")
    print("---------")
    print("7 | 8 | 9")

    while True:
        print_board(board)

        # Player move
        try:
            pos = int(input("Enter your move (1-9): ")) - 1

            if pos < 0 or pos > 8 or board[pos] != " ":
                print("Invalid move! Try again.")
                continue

            board[pos] = "X"

        except ValueError:
            print("Please enter a number between 1 and 9.")
            continue

        result = check_winner(board)
        if result:
            print_board(board)
            display_result(result)
            break

        # Computer move
        print("Computer is thinking...")
        computer_move(board)

        result = check_winner(board)
        if result:
            print_board(board)
            display_result(result)
            break

def display_result(result):
    if result == "X":
        print("🎉 You Win!")
    elif result == "O":
        print("🤖 Computer Wins!")
    else:
        print("🤝 It's a Draw!")

# Multiple rounds
while True:
    play_game()

    choice = input("Play again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing!")
        break