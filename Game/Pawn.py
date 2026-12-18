
def pawn_movement(board, coordinates):
    row, col = coordinates[:2]
    pawn = board[row][col]
    moves = []

    # Forward movement and initial two-square move.
    direction = -1 if pawn > 0 else 1
    start_row = 6 if pawn > 0 else 1
    one_step = row + direction

    if 0 <= one_step < 8 and board[one_step][col] == 0:
        moves.append([one_step, col])

        two_step = row + 2 * direction
        if row == start_row and board[two_step][col] == 0:
            moves.append([two_step, col])

    # Diagonal captures.
    for dc in (-1, 1):
        new_row, new_col = row + direction, col + dc
        if 0 <= new_row < 8 and 0 <= new_col < 8:
            target = board[new_row][new_col]
            if (pawn > 0 and target < 0) or (pawn < 0 and target > 0):
                moves.append([new_row, new_col])

    return moves