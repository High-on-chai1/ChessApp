import pygame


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
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 0,  0,  0,  0,  0,  0,  0,  0],
        [ 1,  1,  1,  1,  1,  1,  1,  1],
        [ 4,  3,  2,  5,  6,  2,  3,  4],
    ]

board = get_number_board()

#core logic of the game is nearly complete we can even play test it slightly, however
#we need to implement a graphical board to make it easier to test,
#two birds with one stone I dont wanna write testing code and then have to code this all anyways

Dragging = False
Selected_Piece = 0
Selected_Square = None
pieceRect = None
Turn = 1 # Indicates whose turn it is. 1 : White. -1 : Black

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

board = get_number_board()
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
pygame.mouse.set_cursor(*pygame.cursors.arrow)

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

White_Pieces =[
pygame.image.load('PiecePngs/Pawn White 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Bishop White 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Knight White 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Rook White 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Queen White 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/King White 288px.png').convert_alpha()
]

Black_Pieces =[
pygame.image.load('PiecePngs/Pawn Black 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Bishop Black 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Knight Black 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Rook Black 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/Queen Black 288px.png').convert_alpha(),
pygame.image.load('PiecePngs/King Black 288px.png').convert_alpha()
]

for i in range(len(White_Pieces)):
    White_Pieces[i] = pygame.transform.smoothscale(White_Pieces[i], (90, 90))

for i in range(len(Black_Pieces)):
    Black_Pieces[i] = pygame.transform.smoothscale(Black_Pieces[i], (90, 90))

def array2pixel(row, col):
    """Convert board coordinates to pixel coordinates."""
    x = 280 + col * 90 
    y = row * 90
    return x, y

def CanPieceExist():

    pass


WHITE = (240, 217, 181)
BROWN = (181, 136, 99)
SQUARE_SIZE = min(screen.get_width(), screen.get_height()) // 8
BOARD_SIZE = SQUARE_SIZE * 8

OFFSET_X = (screen.get_width() - BOARD_SIZE) // 2
OFFSET_Y = (screen.get_height() - BOARD_SIZE) // 2
def draw_board():
    for row in range(8):
        for col in range(8):

            if (row + col) % 2 == 0:
                color = WHITE
            else:
                color = BROWN

            pygame.draw.rect(
                screen,
                color,
                (OFFSET_X + col * SQUARE_SIZE,
                OFFSET_Y + row * SQUARE_SIZE,
                SQUARE_SIZE,
                SQUARE_SIZE)
)

font = pygame.font.Font(None, 60)  # None uses default font, 74 is font size
text_surface = font.render("Hello, Pygame!", True, (255, 255, 255))  # White color  
text_rect = text_surface.get_rect(center=(1050, 50))  # Centered on screen


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #if we hold down/click left mouse button
            mouse_x, mouse_y = pygame.mouse.get_pos() # get coordinates of mouse click
            col = (mouse_x - 280) // 90 #convert it to rows and columns on the board
            row = mouse_y // 90

            if 0 <= row < 8 and 0 <= col < 8:

                if board[row][col] != 0: #as long as the square we clicked isnt 0 meaning there is a piece on it

                    Selected_Piece = board[row][col] #this is the piece itself. Based on this I will make it so it makes a check of all the squares the piece can go.
                    Selected_Square = (row, col) #tuples are immutable, this is the pieces original position

                    if (Selected_Piece < 0 and Turn == -1) or (Selected_Piece > 0 and Turn == 1):
                        LegalMoves = MOVEMENT_FUNCTIONS[abs(Selected_Piece) - 1](board, Selected_Square) 

                        if Selected_Piece > 0:
                            selected_image = White_Pieces[Selected_Piece - 1]

                        else:
                            selected_image = Black_Pieces[-Selected_Piece - 1]

                        pieceRect = (
                            White_Pieces[Selected_Piece - 1].get_rect(center=event.pos)
                            if Selected_Piece > 0
                            else Black_Pieces[-Selected_Piece - 1].get_rect(center=event.pos)
                        )
                        
                        board[Selected_Square[0]][Selected_Square[1]] = 0
                        Dragging = True

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and Dragging: #if left click is released and we are dragging a piece
            mouse_x, mouse_y = event.pos #records last mouse position when the mouse button is released
            old_row, old_col = Selected_Square #original row and column from where piece was picked


            col = (mouse_x - 280) // 90  #converting the mouse position into a row and column on the board
            row = mouse_y // 90
            if 0 <= row < 8 and 0 <= col < 8 and [row, col] in LegalMoves: #checking if mouse is within the bounds of the board
                board[old_row][old_col] = 0   #if so then we place the piece in the new square
                board[row][col] = Selected_Piece
                Turn = Turn * -1
            else:
                board[old_row][old_col] = Selected_Piece

            Dragging = False #resets these variables so they do not persist and cause any future problems
            Selected_Piece = 0
            Selected_Square = None


    #fill the screen with a color to wipe away anything from last frame
    screen.fill((0, 0, 0))

    pygame.display.set_caption("Text Example")
    if Turn > 0:
        Text = font.render("White's Turn", True, (255, 255, 255))
        screen.blit(Text, (1020, 20))
    elif Turn < 0:
        Text = font.render("Black's Turn", True, (255, 255, 255))
        screen.blit(Text, (1020, 20))    

    draw_board() #draws board as it says

    for row in range(8):  #this places the pieces onto the board based on the array values, we can use this to place pieces in their starting positions
        for col in range(8):
            piece = board[row][col]

            if piece != 0:
                position = array2pixel(row, col)
                for i in range(1,7):
                    if piece == i:
                        screen.blit(White_Pieces[i-1], position)
                    elif piece == -i:
                        screen.blit(Black_Pieces[i-1], position)



    if event.type == pygame.MOUSEMOTION and Dragging:
        pieceRect.center = event.pos
    if Dragging:
        screen.blit(selected_image, pieceRect)

        
    pygame.display.flip()   # flip() the display to put your work on screen
    dt = clock.tick(60) / 1000  # dt is delta time in seconds since last frame, used for framerate-
    # limits FPS to 60
    # independent physics.


