
def BQ_target_check(board, R, C, color): #Rook and queen targeting check
    while R < 8 and C < 8 and R >= 0 and C >= 0:
        if board[R][C] == 0:
            continue
        elif abs(board[R][C]) == 2 or abs(board[R][C]) == 5:
            if color > 0 and board[R][C] < 0:
                    return True
            elif color < 0 and board[R][C] > 0:
                    return True
            else:
                  break
        elif color > 0 and board[R][C] > 0:
            break
        elif color < 0 and board[R][C] < 0:
            break
        else:
            break


def RQ_target_check(board, R, C, color): #Bishop and queen targeting check
    while R < 8 and C < 8 and R >= 0 and C >= 0: #checks if a rook or queen exists at square R,C
        if board[R][C] == 0:
            continue
        elif abs(board[R][C]) == 4 or abs(board[R][C]) == 5:
            if color > 0 and board[R][C] < 0:
                    return True
            elif color < 0 and board[R][C] > 0:
                    return True
            else:
                  break
        elif color > 0 and board[R][C] > 0:
            break
        elif color < 0 and board[R][C] < 0:
            break
        else:
            break


def is_square_targeted(board, coordinates, color):
    Attacked = False
    '''Bishop/Queen Diagonal'''
    R, C = coordinates[0], coordinates[1] #checking all four diagonals for a bishop or queen attack
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =+1
            C =+1
            Attacked = BQ_target_check(board, R, C, color)          


    R, C = coordinates[0], coordinates[1]    
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =+1
            C =-1
            Attacked = BQ_target_check(board, R, C, color)


    R, C = coordinates[0], coordinates[1]    
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =-1
            C =-1
            Attacked = BQ_target_check(board, R, C, color)


    R, C = coordinates[0], coordinates[1]    
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =-1
            C =+1
            Attacked = BQ_target_check(board, R, C, color)
            

    '''Rook/Queen Straight'''
    R, C = coordinates[0], coordinates[1] #checking all 4 directions for a rook or queen attack
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =+1
            Attacked = RQ_target_check(board, R, C, color)
        
    R, C = coordinates[0], coordinates[1]
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            R =-1
            Attacked = RQ_target_check(board, R, C, color)

    R, C = coordinates[0], coordinates[1]
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            C =+1
            Attacked = RQ_target_check(board, R, C, color)

    R, C = coordinates[0], coordinates[1]
    for i in range(8):
        while R < 8 and C < 8 and R >= 0 and C >= 0:
            C =-1
            Attacked = RQ_target_check(board, R, C, color)

    
    '''Knight Check'''
    R, C = coordinates[0], coordinates[1]
    for dr, dc in [
        (2, 1), (-2, -1), (1, 2), (-1, -2), #checking if a knight exists in any of the 8 possible knight move positions from the square
        (2, -1), (-2, 1), (-1, 2), (1, -2),
    ]:
        new_row, new_col = R + dr, C + dc

        if not (0 <= new_row < 8 and 0 <= new_col < 8):
            continue

        target = board[new_row][new_col]
        if (color > 0 and target == -3) or (color < 0 and target == 3):
            Attacked = True


    '''Pawn Check'''
    R, C = coordinates[0], coordinates[1]
    if color > 0:
        if board[R - 1][C - 1] == -1 or board[R + 1][C - 1] == -1: #if the color is white, check if pawn exists diagonally one back from it on both directions
            Attacked = True
    elif color < 0:
        if board[R - 1][C + 1] == 1 or board[R + 1][C + 1] == 1: #same for black
            Attacked = True


    '''King Check'''
    R, C = coordinates[0], coordinates[1]
    for dr, dc in [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]:
        new_row, new_col = R + dr, C + dc

        if not (0 <= new_row < 8 and 0 <= new_col < 8):
            continue

        target = board[new_row][new_col]
        if (color > 0 and target == -6) or (color < 0 and target == 6):
            Attacked = True

            
    return Attacked

def is_pinned(board, coordinates, color):
    if color > 0:
        pass
    pass