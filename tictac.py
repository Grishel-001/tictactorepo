import math

# Define the players
HUMAN_PLAYER = 'X'
AI_PLAYER = 'O'

# --- 1. Game Logic Functions ---

def print_board(board):
    """Prints the Tic-Tac-Toe board in a readable format."""
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---|---|---")
    print("\n")

def check_win(board, player):
    """Checks if the given player has won the game."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Horizontal
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Vertical
        [0, 4, 8], [2, 4, 6]             # Diagonal
    ]
    for combo in win_conditions:
        if all(board[i] == player for i in combo):
            return True
    return False

def get_available_moves(board):
    """Returns a list of indices for empty spots on the board."""
    return [i for i, spot in enumerate(board) if spot == ' ']

def is_board_full(board):
    """Checks if the board is full (i.e., a draw)."""
    return ' ' not in board

# --- 2. AI Engine (Minimax) ---

def minimax(board, depth, is_maximizing_player):
    """
    The core Minimax algorithm.
    It recursively explores all possible game states.
    
    - 'is_maximizing_player' is True if it's the AI's turn (wants to maximize score).
    - 'is_maximizing_player' is False if it's the Human's turn (wants to minimize AI's score).
    """
    
    # Base cases (terminal states of the game)
    if check_win(board, AI_PLAYER):
        # AI wins: return a high score (prefer faster wins)
        return 10 - depth
    if check_win(board, HUMAN_PLAYER):
        # Human wins: return a low score (prefer losses that take longer)
        return depth - 10
    if is_board_full(board):
        # Draw: return a neutral score
        return 0

    if is_maximizing_player:
        # --- AI's Turn (Maximizer) ---
        best_score = -math.inf
        for move in get_available_moves(board):
            board[move] = AI_PLAYER
            # Recurse, but now it's the minimizer's turn
            score = minimax(board, depth + 1, False)
            board[move] = ' ' # Undo the move (backtrack)
            best_score = max(score, best_score)
        return best_score
    
    else:
        # --- Human's Turn (Minimizer) ---
        best_score = math.inf
        for move in get_available_moves(board):
            board[move] = HUMAN_PLAYER
            # Recurse, but now it's the maximizer's turn
            score = minimax(board, depth + 1, True)
            board[move] = ' ' # Undo the move (backtrack)
            best_score = min(score, best_score)
        return best_score

def find_best_move(board):
    """
    This function evaluates all possible moves for the AI
    and returns the one with the highest minimax score.
    """
    best_score = -math.inf
    best_move = -1
    
    for move in get_available_moves(board):
        # Make the move hypothetically
        board[move] = AI_PLAYER
        
        # Call minimax on the *opponent's* (minimizing) turn
        # We set depth to 0 for the start of the recursive call
        move_score = minimax(board, 0, False) 
        
        # Undo the move
        board[move] = ' '
        
        if move_score > best_score:
            best_score = move_score
            best_move = move
            
    return best_move

# --- 3. Main Game Loop ---

def main():
    board = [' '] * 9
    print("🤖 Welcome to Unbeatable Tic-Tac-Toe!")
    print("You are 'X'. The AI is 'O'.")
    print("Enter a number from 0 to 8 to make your move.")
    print_board([str(i) for i in range(9)]) # Show the numbered board
    print("Let's begin! You go first.")

    while True:
        # --- Human Player's Turn ---
        try:
            move = int(input("Enter your move (0-8): "))
            
            if move < 0 or move > 8 or board[move] != ' ':
                print("❌ Invalid move! That spot is taken or out of bounds. Try again.")
                continue
                
        except ValueError:
            print("❌ Invalid input! Please enter a number from 0-8.")
            continue
        
        # Make the human's move
        board[move] = HUMAN_PLAYER
        print_board(board)
        
        # Check for game over
        if check_win(board, HUMAN_PLAYER):
            print("🎉 Congratulations! You won!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

        # --- AI Player's Turn ---
        print("AI is thinking...")
        ai_move = find_best_move(board)
        
        board[ai_move] = AI_PLAYER
        print(f"🤖 AI chose position {ai_move}")
        print_board(board)
        
        # Check for game over
        if check_win(board, AI_PLAYER):
            print("💔 The AI has won! Better luck next time.")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()