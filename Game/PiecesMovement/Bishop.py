def bishop_movement(board, coordinates):
    row, col = coordinates[:2]
    piece = board[row][col]
    moves = []
    if piece == 2 or piece == -2:
        for dr, dc in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
            new_row, new_col = row + dr, col + dc

            while 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]

                if target == 0:
                    moves.append([new_row, new_col])
                elif piece > 0 and target < 0:
                    moves.append([new_row, new_col])
                    break
                elif piece < 0 and target > 0:
                    moves.append([new_row, new_col])
                    break
                else:
                    break

                new_row += dr
                new_col += dc
    else:
        pass
    return moves
