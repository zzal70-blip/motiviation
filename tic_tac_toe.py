board = [" " for _ in range(9)]
player = "X"
moves = 0

def show_board():
    print()
    for row in range(3):
        start = row * 3
        print(" " + " | ".join(board[start:start + 3]))
        if row < 2:
            print("---+---+---")

def check_winner():
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in lines:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

print("Tic-Tac-Toe")
print("Choose a square from 1 to 9.")

while True:
    show_board()

    try:
        position = int(input(f"Player {player}, choose a square: "))
    except ValueError:
        print("Enter a number.")
        continue

    if position < 1 or position > 9:
        print("Choose a number from 1 to 9.")
        continue

    if board[position - 1] != " ":
        print("That square is already taken.")
        continue

    board[position - 1] = player
    moves += 1

    winner = check_winner()

    if winner:
        show_board()
        print("Player", winner, "wins!")
        break

    if moves == 9:
        show_board()
        print("The game is a draw.")
        break

    match player:
        case "X":
            player = "O"
        case "O":
            player = "X"
