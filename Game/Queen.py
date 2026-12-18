

def queen_movement(board, coordinates):
    row, col = coordinates[:2]
    piece = board[row][col]
    moves = []

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]

    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc

        while 0 <= new_row < 8 and 0 <= new_col < 8:
            target = board[new_row][new_col]

            if target == 0:
                moves.append([new_row, new_col])
            elif (piece > 0 and target < 0) or (piece < 0 and target > 0):
                moves.append([new_row, new_col])
                break
            else:
                break

            new_row += dr
            new_col += dc

    return moves
