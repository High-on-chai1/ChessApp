#core logic of the game is nearly complete we can even play test it slightly, however
#we need to implement a graphical board to make it easier to test,
#two birds with one stone I dont wanna write testing code and then have to code this all anyways
import pygame
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
pygame.mouse.set_cursor(*pygame.cursors.arrow)

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)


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

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # fill the screen with a color to wipe away anything from last frame
    screen.fill((0, 0, 0))

    # flip() the display to put your work on screen
    draw_board()
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000
