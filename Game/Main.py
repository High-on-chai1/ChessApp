from PiecesMovement.Bishop import bishop_movement
from PiecesMovement.King import king_movement
from PiecesMovement.Knight import knight_movement
from PiecesMovement.Pawn import pawn_movement
from PiecesMovement.Queen import queen_movement
from PiecesMovement.Rook import rook_movement

MOVEMENT_FUNCTIONS = [
    pawn_movement,
    bishop_movement,
    knight_movement,
    rook_movement,
    queen_movement,
    king_movement,
]


def get_number_board():
    """Return the starting board. Positive = White, negative = Black."""
    return [
        [-4, -3, -2, -5, -6, -2, -3, -4],
        [-1, -1, -1, -1, -1, -1, -1, -1],
        [ -1,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 1,  1,  1,  1,  1,  1,  1,  1],
        [ 4,  3,  2,  5,  6,  2,  3,  4],
    ]
board = get_number_board()
print(MOVEMENT_FUNCTIONS[0](get_number_board(), [2,0]))
print(board[1][0])
print(board[2][0])
print(board[3][0])