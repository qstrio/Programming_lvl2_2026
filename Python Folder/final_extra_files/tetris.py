# Tetris
# Author: Sarah Wang

# idea to make pieces stack: check if the square below a piece is being drawn on a space whose coordinates are already stored in locked_pieces. if the x/y coords match, y and x vel = 0, and put into locked pieces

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

colours = [RED, GREEN, BLUE]

# CONSTANTS
WIDTH = 500
HEIGHT = 1000
SIZE = (WIDTH, HEIGHT)

GRID_SIZE = 50

score = 0

lock_count = 0


# Tetromino shapes. Each rotation of a piece is a separate shape, as I couldn't figure out the algorithm for how to rotate them.
# I think I have like 4 layers of nested lists and 3 redundant functions. this is how you know it's not ai

i_piece = [[".", ".", ".", "."]]
i_piece_r1 = [["."], ["."], ["."], ["."]]
i_pieces = [i_piece, i_piece_r1]

t_piece = [[".", ".", "."], ["", ".", ""]]
t_piece_r1 = [["", "."], [".", "."], ["", "."]]
t_piece_r2 = [["", ".", ""], [".", ".", "."]]
t_piece_r3 = [[".", ""], [".", "."], [".", ""]]
t_pieces = [t_piece, t_piece_r1, t_piece_r2, t_piece_r3]

s_piece = [["", ".", "."], [".", ".", ""]]
s_piece_r1 = [[".", ""], [".", "."], ["", "."]]
s_pieces = [s_piece, s_piece_r1]

z_piece = [[".", ".", ""], ["", ".", "."]]
z_piece_r1 = [["", "."], [".", "."], [".", ""]]
z_pieces = [z_piece, z_piece_r1]

l_piece = [[".", ""], [".", ""], [".", "."]]
j_piece = [["", "."], ["", "."], [".", "."]]
o_piece = [[".", "."], [".", "."]]

pieces = [i_pieces, t_pieces, s_pieces, z_pieces]
locked_pieces = []


class Tetromino(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.y_vel = 50
        self.x_vel = 0
        self.length = 1
        self.piece = random.choice(pieces)
        self.colour = random.choice(colours)
        self.rotation = 0
        self.orientation = self.piece[self.rotation]
        self.x = WIDTH // 2
        self.y = 50

    def check_lock(self):
        reached_floor = self.y + (len(self.orientation) * GRID_SIZE) >= HEIGHT
        # blocks_collided = pygame.sprite.spritecollide(self, locked_pieces, False)
        if reached_floor:
            global lock_count
            locked_pieces.append(self.orientation)
            locked_pieces.append(self.x)
            locked_pieces.append(self.y)
            locked_pieces.append(self.colour)
            lock_count += 1
            return True

    def move_right(self):
        reached_floor = self.y + (len(self.orientation) * GRID_SIZE) >= HEIGHT
        reached_wall = self.x + (len(self.orientation[0]) * GRID_SIZE) >= WIDTH
        if reached_floor or reached_wall:
            self.x_vel = 0
        self.x += self.x_vel

    def move_left(self):
        reached_floor = self.y + (len(self.orientation) * GRID_SIZE) >= HEIGHT
        reached_wall = self.x <= 0
        if reached_floor or reached_wall:
            self.x_vel = 0
        self.x += self.x_vel

    def move_down(self):
        if self.y + (len(self.orientation) * GRID_SIZE) >= HEIGHT:
            self.y_vel = 0
        self.y += self.y_vel

    def draw(self):
        """starts off the function which draws pieces through recursion, row by row"""
        self.orientation = self.piece[self.rotation % len(self.piece)]
        row = self.orientation[0]
        for c, block in enumerate(row):
            if block == ".":
                rect = (
                    self.x + c * GRID_SIZE,
                    self.y,
                    GRID_SIZE - 1,
                    GRID_SIZE - 1,
                )
                pygame.draw.rect(screen, self.colour, rect)

            if c == len(row) - 1:
                draw_row(self.x, self.y, 0, self.orientation, self.colour)


def draw_grid(block_size):
    """draws the 20x10 tetris grid in grey"""
    for x in range(0, WIDTH, block_size):
        for y in range(0, HEIGHT, block_size):
            rect = pygame.Rect(x, y, block_size, block_size)
            pygame.draw.rect(screen, GREY, rect, 1)


def show_text(text, x, y, size, font="Arial"):
    """function that puts text on the screen for cleanliness"""

    text_font = pygame.font.SysFont(font, size)
    text_render = text_font.render(text, True, WHITE)
    text_rect = text_render.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_render, text_rect)


def draw_row(x, y, starting_row, piece, colour):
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
                pygame.draw.rect(screen, colour, rect)

            if c == len(row) - 1:
                draw_row(x, y, starting_row + 1, piece, colour)


def draw_locked_pieces(starting_row, piece, x, y, colour):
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
                pygame.draw.rect(screen, colour, rect)

            if c == len(row) - 1:
                draw_row(x, y, starting_row + 1, piece, colour)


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
    fall_time = 50  # game updates every time this many miliseconds pass

    piece = Tetromino()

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
                if event.key == pygame.K_LEFT:
                    piece.x_vel = -50
                    piece.move_left()

                if event.key == pygame.K_RIGHT:
                    piece.x_vel = 50
                    piece.move_right()

                if event.key == pygame.K_UP:
                    piece.rotation += 1

        # ------ GAME LOGIC
        delta_time = clock.get_rawtime()
        # Add the delta time to the fall time
        game_time += delta_time
        if game_time >= fall_time:
            # Move the piece down
            piece.move_down()
            if piece.check_lock():
                piece = Tetromino()
            game_time = 0

        # ------ DRAWING TO SCREEN
        screen.fill(BLACK)
        draw_grid(GRID_SIZE)
        piece.draw()
        if lock_count >= 1:
            for i in range(lock_count):
                j = i + 1
                draw_locked_pieces(
                    0,
                    locked_pieces[-4 + j * 4],
                    locked_pieces[-3 + j * 4],
                    locked_pieces[-2 + j * 4],
                    locked_pieces[-1 + j * 4],
                )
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
