
def knight_movement(board, coordinates):
    row, col = coordinates[:2]
    piece = board[row][col]
    moves = []

    for dr, dc in [
        (2, 1), (-2, -1), (1, 2), (-1, -2),
        (2, -1), (-2, 1), (-1, 2), (1, -2),
    ]:
        new_row, new_col = row + dr, col + dc

        if not (0 <= new_row < 8 and 0 <= new_col < 8):
            continue

        target = board[new_row][new_col]
        if target == 0 or (piece > 0 and target < 0) or (piece < 0 and target > 0):
            moves.append([new_row, new_col])

    return moves
