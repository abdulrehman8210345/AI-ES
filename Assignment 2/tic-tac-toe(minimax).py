import random

game_board = [' ' for _ in range(9)]

def display_board():
    print()
    print(game_board[0] + ' | ' + game_board[1] + ' | ' + game_board[2])
    print('--+---+--')
    print(game_board[3] + ' | ' + game_board[4] + ' | ' + game_board[5])
    print('--+---+--')
    print(game_board[6] + ' | ' + game_board[7] + ' | ' + game_board[8])
    print()

def player_turn():
    while True:
        position = input("Enter your move (1-9): ")
        if position.isdigit():
            position = int(position) - 1
            if 0 <= position <= 8:
                if game_board[position] == ' ':
                    game_board[position] = 'X'
                    break
                else:
                    print("That spot is already taken. Try again.")
            else:
                print("Please enter a number between 1 and 9.")
        else:
            print("Please enter a valid number.")

def computer_turn():
    best_score = -float('inf')
    best_position = None
    
    for position in range(9):
        if game_board[position] == ' ':
            game_board[position] = 'O'
            score = evaluate_position(False)
            game_board[position] = ' '
            if score > best_score:
                best_score = score
                best_position = position
    
    if best_position is not None:
        game_board[best_position] = 'O'

def evaluate_position(is_maximizing):
    if has_won('O'):
        return 1
    if has_won('X'):
        return -1
    if is_board_full():
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for position in range(9):
            if game_board[position] == ' ':
                game_board[position] = 'O'
                score = evaluate_position(False)
                game_board[position] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for position in range(9):
            if game_board[position] == ' ':
                game_board[position] = 'X'
                score = evaluate_position(True)
                game_board[position] = ' '
                best_score = min(score, best_score)
        return best_score

def has_won(player_symbol):
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]             
    ]
    
    for pattern in win_patterns:
        if game_board[pattern[0]] == game_board[pattern[1]] == game_board[pattern[2]] == player_symbol:
            return True
    return False

def is_board_full():
    return ' ' not in game_board

def play_game():
    print("Welcome to Tic-Tac-Toe!")
    display_board()

    while True:
        player_turn()
        display_board()
        
        if has_won('X'):
            print("Congratulations! You win! 🎉")
            break
            
        if is_board_full():
            print("It's a draw! 🤝")
            break

        print("AI is thinking...")
        computer_turn()
        display_board()
        
        if has_won('O'):
            print("Computer wins! 🤖")
            break
            
        if is_board_full():
            print("It's a draw! 🤝")
            break

play_game()