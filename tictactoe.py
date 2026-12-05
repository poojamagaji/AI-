board = [" "] * 9

def show():
    print(board[0:3])
    print(board[3:6])
    print(board[6:9])

while True:
    show()

    x = int(input("Enter position (1-9): ")) - 1

    if board[x] == " ":
        board[x] = "X"
    else:
        print("Invalid move")
        continue

    if " " not in board:
        show()
        print("Draw")
        break

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            break

    if " " not in board:
        show()
        print("Draw")
        break
