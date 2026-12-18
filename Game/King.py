
def king_movement(board, coordinates):
    """
    Generate adjacent king moves only.

    Check filtering and castling are deliberately excluded until the
    attack-detection and special-move systems are implemented.
    """
    row, col = coordinates[:2]
    king = board[row][col]
    moves = []

    for dr, dc in [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]:
        new_row, new_col = row + dr, col + dc

        if not (0 <= new_row < 8 and 0 <= new_col < 8):
            continue

        target = board[new_row][new_col]
        if target == 0 or (king > 0 and target < 0) or (king < 0 and target > 0):
            moves.append([new_row, new_col])

    return moves
