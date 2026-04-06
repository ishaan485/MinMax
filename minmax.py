import math

# Initialize board
board = [' ' for _ in range(9)]

# Print board
def print_board():
    for i in range(3):
        print(board[i*3] + " | " + board[i*3+1] + " | " + board[i*3+2])
        if i < 2:
            print("--+---+--")

# Check winner
def check_winner():
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # cols
        [0,4,8],[2,4,6]           # diagonals
    ]
    
    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] != ' ':
            return board[cond[0]]
    
    if ' ' not in board:
        return 'Draw'
    
    return None

# Minimax function
def minimax(is_maximizing):
    result = check_winner()
    
    if result == 'X':
        return 1
    elif result == 'O':
        return -1
    elif result == 'Draw':
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(False)
                board[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(True)
                board[i] = ' '
                best_score = min(score, best_score)
        return best_score

# Find best move
def best_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# Game loop
def play_game():
    print("Tic-Tac-Toe (You = O, AI = X)")
    
    while True:
        print_board()
        
        # Player move
        user = int(input("Enter position (0-8): "))
        if board[user] != ' ':
            print("Invalid move!")
            continue
        board[user] = 'O'
        
        if check_winner():
            break
        
        # AI move
        ai_move = best_move()
        board[ai_move] = 'X'
        
        if check_winner():
            break

    print_board()
    result = check_winner()
    
    if result == 'Draw':
        print("It's a Draw!")
    else:
        print(f"{result} wins!")

# Run game