def PawnPromotion(board, coordinates):
    Row, Col = coordinates[:2]
    Pawn = board[Row][Col]
    if Pawn > 0 and Row == 0:
        PromoteTo = int(input())
        if PromoteTo == 2:
            board[Row][Col] = 2
        elif PromoteTo == 3:
            board[Row][Col] = 3
        elif PromoteTo == 4:
            board[Row][Col] = 4
        elif PromoteTo == 5:
            board[Row][Col] = 5
    elif Pawn < 0 and Row == 7:
        PromoteTo = int(input())
        if PromoteTo == -2:
            board[Row][Col] = -2
        elif PromoteTo == -3:
            board[Row][Col] = -3
        elif PromoteTo == -4:
            board[Row][Col] = -4
        elif PromoteTo == -5:
            board[Row][Col] = -5    
    pass