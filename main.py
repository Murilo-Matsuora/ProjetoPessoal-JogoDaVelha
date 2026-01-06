def print_board():
    print("\n")
    for i in range(len(board)):
        if i > 0:
            print("-----------")
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
    print("\n")

def detect_win(team):
    # Detect three in a row for the rows.
    for row in board:
        won = True
        for square in row:
            if square != team:
                won = False

        if won:
            return True
    
    # Detect three in a row for the columns.
    for col_index in range(3):
        won = True
        for row in board:
            if row[col_index] != team:
                won = False

        if won:
            return True
        
    # Detect three in a row for the principal diagonal.
    won = True
    for i in range(3):
        if board[i][i] != team:
            won = False

    if won:
        return True
    
    # Detect three in a row for the secondary diagonal.
    won = True
    for i in range(3):
        if board[i][2-i] != team:
            won = False

    if won:
        return True
        
    return False


board = [[' ' for _ in range(3)] for _ in range(3)]
print_board()

game_over = False
turn = 0
while not game_over:
    player_turn = 'O' if turn%2==0 else 'X'

    row = int(input(f"{player_turn}'s turn. What row do you want to play? (1-3):\n")) - 1
    col = int(input(f"{player_turn}'s turn. What col do you want to play? (1-3):\n")) - 1
    while board[row][col] != ' ':
        print("That square is already occupied.")
        row = int(input(f"{player_turn}'s turn. What row do you want to play? (1-3):\n")) - 1
        col = int(input(f"{player_turn}'s turn. What col do you want to play? (1-3):\n")) - 1

    board[row][col] = player_turn

    print_board()
    if detect_win(player_turn):
        print(f"Congratilations player {player_turn}! You won!")
        game_over = True
    
    turn += 1

    if turn == 9:
        print("It's a tie.")
        game_over = True
    