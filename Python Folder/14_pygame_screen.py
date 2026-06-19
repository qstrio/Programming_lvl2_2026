# Screens and Text
# Author: Ubial
# Date: 26 May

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
WIDTH = 800
HEIGHT = 600
SIZE = (WIDTH, HEIGHT)


def menu(screen: pygame.Surface, clock: pygame.time.Clock) -> str:
    """Display a set of choices.
    Depending on the choice, return a string.

    Params:
        screen - screen to draw on
        clock - to refresh the frame

    Returns:
        "game" - if the user wants to play
        "done" - if the user wants to quit
    """
    arial_font = pygame.font.SysFont("Arial", 48)
    menu_text = arial_font.render("Play? End?", True, BLACK)

    # ------------ MENU LOOP
    while True:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # User presses RED X
                return "done"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return "game"
                if event.key == pygame.K_ESCAPE:
                    return "done"

        # ------ GAME LOGIC

        # ------ DRAWING TO SCREEN
        screen.fill(WHITE)  # Background
        screen.blit(
            menu_text,
            (
                (WIDTH // 2 - menu_text.width // 2),
                (HEIGHT // 2 - menu_text.height // 2),
            ),
        )

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps


def game(screen: pygame.Surface, clock: pygame.time.Clock):
    """Game placeholder.

    Params:
        screen - screen to draw on
        clock - to refresh the frame
    """
    comicsans_font = pygame.font.SysFont("Comic Sans MS", 96)
    menu_text = comicsans_font.render("GAME", True, WHITE)

    # ------------ MENU LOOP
    while True:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # User presses RED X
                return "done"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        # ------ GAME LOGIC

        # ------ DRAWING TO SCREEN
        screen.fill(BLUE)  # Background
        screen.blit(
            menu_text,
            (
                (WIDTH // 2 - menu_text.width // 2),
                (HEIGHT // 2 - menu_text.height // 2),
            ),
        )

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps


def main():
    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Your Title Here")

    # Variables
    clock = pygame.time.Clock()

    while True:
        choice = menu(screen, clock)

        if choice == "done":
            break
        elif choice == "game":
            game(screen, clock)

    pygame.quit()


if __name__ == "__main__":
    main()
