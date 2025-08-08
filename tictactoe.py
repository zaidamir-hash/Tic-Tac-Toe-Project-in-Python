
"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    xcount =0
    ocount =0
    for row in board:
        xcount += row.count("X")
        ocount += row.count("O")

    if xcount > ocount:
        return "O"
    else:
        return "X"
    

def actions(board):

    actions = set()
    for i in range (3):
        for j in range (3):
            if board[i][j] is None:
                actions.add((i,j))
    
    return actions

  


def result(board, action): 
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i,j = action

    if board[i][j] is not None: 
        raise Exception("Invalid move")
    
    
    import copy
    newboard = copy.deepcopy(board)
    player_turn =player(board)
    newboard[i][j] = player_turn

    return newboard
    

   


def winner(board):
    """
    Returns the winner of the game, if there is one.

    
    """

    for i in range(3):
        if(board[i][0]== board[i][1]== board[i][2] and board[i][0] is not None):
            return board[i][0]
        

    for j in range(3):
        if(board[0][j]== board[1][j]== board[2][j] and board[0][j] is not None ):
            return board[0][j]
        

    if (board[0][0]== board[1][1] == board [2][2]and board[0][0]is  not None):
        return board[0][0]
    
    if (board[0][2]== board[1][1]== board[2][0] and board [0][2] is not None):
        return board[0][2]

    
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    
    if winner(board) is not None:
        return True

    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                return False

    return True
    
    


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winnerplayer = winner(board)

    if winnerplayer == "X":
        return 1
    elif winnerplayer == "O":
        return -1
    
    else:
        return 0
    
    


def minimax(board):
    """
    Returns the optimal move for the current player on the board.
    If the board is terminal, returns None.
    """
    if terminal(board):
        return None

    current_player = player(board)
    
    if current_player == X:
        # X wants to maximize the score
        best_value = -math.inf
        best_action = None
        
        for action in actions(board):
            # Get the board state after making this move
            new_board = result(board, action)
            # Get the minimum value the opponent can force
            value = min_value(new_board)
            
            if value > best_value:
                best_value = value
                best_action = action
                
        return best_action
    
    else:  # current_player == O
        # O wants to minimize the score
        best_value = math.inf
        best_action = None
        
        for action in actions(board):
            # Get the board state after making this move
            new_board = result(board, action)
            # Get the maximum value the opponent can force
            value = max_value(new_board)
            
            if value < best_value:
                best_value = value
                best_action = action
                
        return best_action

def max_value(board):
    """
    Returns the maximum utility value for X player from the given board state.
    """
    if terminal(board):
        return utility(board)
        
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v

def min_value(board):
    """
    Returns the minimum utility value for O player from the given board state.
    """
    if terminal(board):
        return utility(board)
        
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v

    
