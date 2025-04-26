
game_board = [' ' for _ in range(9)]


def show_game_board():
    print()
    print(game_board[0] + ' | ' + game_board[1] + ' | ' + game_board[2])
    print('--+---+--')
    print(game_board[3] + ' | ' + game_board[4] + ' | ' + game_board[5])
    print('--+---+--')
    print(game_board[6] + ' | ' + game_board[7] + ' | ' + game_board[8])
    print()


def has_player_won(player_symbol):
    winning_patterns = [
        (0,1,2), (3,4,5), (6,7,8), 
        (0,3,6), (1,4,7), (2,5,8), 
        (0,4,8), (2,4,6)            
    ]
    for pattern in winning_patterns:
        if game_board[pattern[0]] == game_board[pattern[1]] == game_board[pattern[2]] == player_symbol:
            return True
    return False


def is_game_draw():
    return ' ' not in game_board


def handle_player_turn():
    while True:
        try:
            position = int(input("Choose a position (0-8): "))
            if 0 <= position <= 8 and game_board[position] == ' ':
                game_board[position] = 'X'
                break
            else:
                print("That position is invalid or already taken. Try again.")
        except ValueError:
            print("Please enter a number between 0 and 8.")


def find_best_computer_move():
    best_score = -float('inf')
    best_position = None
    
    for position in range(9):
        if game_board[position] == ' ':
            game_board[position] = 'O'
            move_score = evaluate_position(False, -float('inf'), float('inf'))
            game_board[position] = ' '
            
            if move_score > best_score:
                best_score = move_score
                best_position = position
                
    if best_position is not None:
        game_board[best_position] = 'O'

def evaluate_position(is_computer_turn, alpha, beta):
    if has_player_won('O'):
        return 1  
    if has_player_won('X'):
        return -1  
    if is_game_draw():
        return 0  
    
    if is_computer_turn:
        best_score = -float('inf')
        for position in range(9):
            if game_board[position] == ' ':
                game_board[position] = 'O'
                score = evaluate_position(False, alpha, beta)
                game_board[position] = ' '
                
                best_score = max(score, best_score)
                alpha = max(alpha, score)
                
                if beta <= alpha:
                    break  
                    
        return best_score
    else:
        best_score = float('inf')
        for position in range(9):
            if game_board[position] == ' ':
                game_board[position] = 'X'
                score = evaluate_position(True, alpha, beta)
                game_board[position] = ' '
                
                best_score = min(score, best_score)
                beta = min(beta, score)
                
                if beta <= alpha:
                    break  
                    
        return best_score

def play_tic_tac_toe():
    print("Welcome to Tic-Tac-Toe!")
    show_game_board()

    while True:
     
        handle_player_turn()
        show_game_board()
        
        if has_player_won('X'):
            print("Congratulations! You've won the game!")
            break
            
        if is_game_draw():
            print("It's a draw! Good game!")
            break

        print("AI is thinking...")
        find_best_computer_move()
        show_game_board()
        
        if has_player_won('O'):
            print("AI has won this time!")
            break
            
        if is_game_draw():
            print("It's a draw! Good game!")
            break

if __name__ == "__main__":
    play_tic_tac_toe()