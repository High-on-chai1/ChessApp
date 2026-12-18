"""
Extracted reusable parts of the original chess project.

Preserved:
- Signed-integer board representation
- Original 8x8 coordinate convention (row 0 = rank 8, row 7 = rank 1)
- Basic movement generation for all six piece types
- Basic notation and square conversion

Intentionally not included:
- Castling (original implementation was incomplete and changed rights while
  merely checking a move)
- The original IsSquareTargeted implementation (marked WIP and coupled to
  incomplete king/castling logic)
- The terminal game loop

Important:
These are pseudo-legal movement generators, not a complete legal chess engine.
They do not yet enforce king safety, pins, en passant, promotion, or game endings.
"""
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

def get_piece_moves(board, position):
    """Get pseudo-legal moves for the piece at [row, column]."""
    row, col = position
    piece = board[row][col]

    if piece == 0:
        return []

    return MOVEMENT_FUNCTIONS[abs(piece) - 1](board, position)



