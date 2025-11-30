"""
Draws a tic-tac-toe board.
P = "X", "O", or " "
Params:
board:
[
[P, P, P],
[P, P, P],
[P, P, P]
]
"""
def draw_board(board):
    print(board[0][0] + "|" + board[1][0] + "|" + board[2][0])
    print("-----")
    print(board[0][1] + "|" + board[1][1] + "|" + board[2][1])
    print("-----")
    print(board[0][2] + "|" + board[1][2] + "|" + board[2][2])

