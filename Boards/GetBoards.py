def get_number_board():
    """Return the starting board. Positive = White, negative = Black."""
    return [
        [-4, -3, -2, -5, -6, -2, -3, -4],
        [-1, -1, -1, -1, -1, -1, -1, -1],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 1,  1,  1,  1,  1,  1,  1,  1],
        [ 4,  3,  2,  5,  6,  2,  3,  4],
    ]


def get_letter_board():
    """Return square names in the same orientation as the numeric board."""
    return [
        ["A8", "B8", "C8", "D8", "E8", "F8", "G8", "H8"],
        ["A7", "B7", "C7", "D7", "E7", "F7", "G7", "H7"],
        ["A6", "B6", "C6", "D6", "E6", "F6", "G6", "H6"],
        ["A5", "B5", "C5", "D5", "E5", "F5", "G5", "H5"],
        ["A4", "B4", "C4", "D4", "E4", "F4", "G4", "H4"],
        ["A3", "B3", "C3", "D3", "E3", "F3", "G3", "H3"],
        ["A2", "B2", "C2", "D2", "E2", "F2", "G2", "H2"],
        ["A1", "B1", "C1", "D1", "E1", "F1", "G1", "H1"],
    ]

def notation(piece_number, board=None):
    """Return the piece letter used by the original proof-of-concept notation."""
    piece_type = ["", "B", "N", "R", "Q", "K"]
    return piece_type[abs(piece_number) - 1]


def find_index(destination_square):
    """Convert a square such as 'E4' to [row, column], or return None."""
    if not isinstance(destination_square, str):
        return None

    square = destination_square.strip().upper()
    if len(square) != 2:
        return None

    file_letter, rank = square[0], square[1]
    if file_letter not in "ABCDEFGH" or rank not in "12345678":
        return None

    return [8 - int(rank), ord(file_letter) - ord("A")]


