# tetris

import random

import pygame

pygame.init()

# COLOURS - (R, G, B)
# CONSTANTS ALL HAVE CAPS FOR THEIR NAMES
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GREY = (128, 128, 128)

# CONSTANTS
WIDTH = 500
HEIGHT = 1000
SIZE = (WIDTH, HEIGHT)

GRID_SIZE = 50

score = 0


# Tetromino shapes

i_piece = [[".", ".", ".", "."], [""]]
t_piece = [[".", ".", "."], ["", ".", ""]]
s_piece = [["", ".", "."], [".", ".", ""]]
z_piece = [[".", ".", ""], ["", ".", "."]]
l_piece = [[".", ""], [".", ""], [".", "."]]
j_piece = [["", "."], ["", "."], [".", "."]]
o_piece = [[".", "."], [".", "."]]

pieces = [i_piece, t_piece, s_piece, z_piece, l_piece, j_piece, o_piece]

# maybe make a dictionary to store the amount of rotations? or the number of rows each piece has?


class Tetromino(pygame.sprite.Sprite):
    def __init__(self, x, y, piece) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.piece = piece
        self.rotation = 0

    def check_space():
        """every time the block moves, it checks if the point a few pixels below it is the bottom or another block. if it is, the block stops in place and locks. after the block locks, create a new piece."""
        pass

    def check_full():
        """after the piece stops, check if any of the lines are full"""
        pass

    def clear():
        """clear lines and move everything down"""
        pass


class Tetris:
    def __init__(self, x, y) -> None:
        super().__init__()
        self.locked = False
        self.x = x
        self.y = y
        self.piece = self.new_piece()

    def new_piece(self):
        shape = random.choice(pieces)
        return Tetromino(WIDTH // 2, 0, shape)

    def draw_row(self, x, y, starting_row, piece):
        """a function which draws pieces through recursion, row by row"""
        if starting_row <= len(piece) - 1:
            row = piece[starting_row]
            for c, block in enumerate(row):
                if block == ".":
                    rect = (
                        x + c * GRID_SIZE,
                        y + (starting_row * GRID_SIZE),
                        GRID_SIZE - 1,
                        GRID_SIZE - 1,
                    )
                    pygame.draw.rect(screen, BLUE, rect)

                if c == len(row) - 1:
                    draw_row(x, y, starting_row + 1, piece)

    def update(self):
        """Move the tetromino down one cell"""
        self.piece.y += 1


def draw_grid(block_size):
    """draws the 20x10 tetris grid in grey"""
    for x in range(0, WIDTH, block_size):
        for y in range(0, HEIGHT, block_size):
            rect = pygame.Rect(x, y, block_size, block_size)
            pygame.draw.rect(screen, GREY, rect, 1)


def show_text(text, x, y, size, font="Arial"):
    """function that puts text on the screen for cleanliness,
    heavily inspired by the function draw_text from George's Jungle Jam"""

    text_font = pygame.font.SysFont(font, size)
    text_render = text_font.render(text, True, WHITE)
    text_rect = text_render.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_render, text_rect)


def draw_row(x, y, starting_row, piece):
    """a function which draws pieces through recursion, row by row"""
    if starting_row <= len(piece) - 1:
        row = piece[starting_row]
        for c, block in enumerate(row):
            if block == ".":
                rect = (
                    x + c * GRID_SIZE,
                    y + (starting_row * GRID_SIZE),
                    GRID_SIZE - 1,
                    GRID_SIZE - 1,
                )
                pygame.draw.rect(screen, BLUE, rect)

            if c == len(row) - 1:
                draw_row(x, y, starting_row + 1, piece)


def add_piece():
    shape = random.choice(pieces)
    return Tetromino(WIDTH // 2, 0, shape)


def main_menu() -> str:
    arial_font = pygame.font.SysFont("Arial", 48)
    menu_text = arial_font.render("Tetris!", True, WHITE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # User presses RED X
                return "exit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return "enter"
                if event.key == pygame.K_RETURN:
                    return "exit"

        # ------ DRAWING TO SCREEN
        screen.fill(BLACK)  # Background
        screen.blit(
            menu_text,
            (
                (WIDTH // 2 - menu_text.width // 2),
                (HEIGHT // 2 - menu_text.height // 2),
            ),
        )
        show_text("L/R Arrow Keys Move Blocks", 250, 550, 25)
        show_text("Up Arrow Rotates Blocks", 250, 600, 25)
        show_text("Press Space to Enter!", 250, 750, 25)

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps


def game():
    game_time = 0
    current_game = Tetris(100, 100)
    fall_time = 100  # game updates every time this many miliseconds pass

    # ------------ MENU LOOP
    while True:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # User presses RED X
                return "exit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "exit"

        # ------ GAME LOGIC
        delta_time = clock.get_rawtime()
        # Add the delta time to the fall time
        game_time += delta_time
        if game_time >= fall_time:
            # Move the piece down
            current_game.update()
            fall_time = 0
            pass

        # ------ DRAWING TO SCREEN
        screen.fill(BLACK)
        draw_grid(GRID_SIZE)

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps


def main():
    # Creating the Screen
    global screen
    global clock
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Tetris")
    # Variables
    clock = pygame.time.Clock()

    # The game responds to the player's decision
    while True:
        choice = main_menu()
        if choice == "exit":
            break
        elif choice == "enter":
            game()

    pygame.quit()


if __name__ == "__main__":
    main()
