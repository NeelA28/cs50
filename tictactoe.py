"""
Tic Tac Toe Player
"""

import math
from copy import deepcopy
from typing import final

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
    """
    Returns player who has the next turn on a board.
    """
    numX = 0
    numY = 0
    for x in board:
        for y in x:
            if y == "X":
                numX = numX+1
            elif y == "O":
                numY = numY+1
    if numX == 0:
        return "X"
    elif numX == numY:
        return "X"
    else:
        return "O"

    #raise NotImplementedError


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    action = set()
    for i in range(0,3):
        for j in range(0,3):
            if board[i][j] is None:
                act = (i,j)
                action.add(act)
    return action
    #raise NotImplementedError


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
        raise Exception("Not Valid Action")

    i = action[0]
    j = action[1]
    new_board = deepcopy(board)
    new_board[i][j] = player(board)
    return new_board

    #raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in range(0,3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            return board[row][0]
        if board[0][row] == board[1][row] == board[2][row] and board[0][row] is not None:
            return board[0][row]
    if board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0]:
        return board[1][1]
    return None

    #raise NotImplementedError


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    a = True
    for row in board:
        for col in row:
            if col is None:
                a = False

    if winner(board) is not None or a:
        return True
    return False


    #raise NotImplementedError


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == "X":
        return 1
    elif winner(board) == "O":
        return -1
    return 0
    #raise NotImplementedError


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    def maximum(b):
        if terminal(b):
            return utility(b)
        v = -2
        for action in actions(b):
            v = max(v,minimum(result(b,action)))
        return v

    def minimum(b):
        if terminal(b):
            return utility(b)
        v = 2
        for action in actions(b):
            v = min(v,maximum(result(b,action)))
        return v

    if player(board) == "X":
        v = -2
        act = (0,0)
        for action in actions(board):
            if v < minimum(result(board,action)):
                v = minimum(result(board, action))
                act = action
        return act
    if player(board) == "O":
        v = 2
        act = (0,0)
        for action in actions(board):
            print(f"({action[0]},{action[1]}), {minimum(result(board,action))}")
            if v > maximum(result(board,action)):
                v = maximum(result(board,action))
                act = action
        print(f"({act[0]},{act[1]})")
        return act
    #raise NotImplementedError
