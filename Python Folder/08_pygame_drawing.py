# Your Title Here
# Author: Sarah wang
# Date: 29 april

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
WIDTH = 1920
HEIGHT = 1080
SIZE = (WIDTH, HEIGHT)


def main():
    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Pygame Drawing")

    # Variables
    done = False
    clock = pygame.time.Clock()
    dvd_x = WIDTH // 2 + random.randint(0, 400)
    dvd_y = HEIGHT // 2 + random.randint(0, 400)
    dvd_x_vel = 5
    dvd_y_vel = 5

    # load the dvd image
    dvd_image = pygame.image.load("Data/dvd-logo.png")
    dvd_image = pygame.transform.scale_by(dvd_image, 0.125)

    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # ------ GAME LOGIC
        # dvd_image movement l to r
        dvd_x += dvd_x_vel
        # horizontal bounce
        # Left to right on the right edge of screen
        if (dvd_x + dvd_image.width) >= WIDTH:
            dvd_x_vel = -dvd_x_vel
        if dvd_x <= 0:
            dvd_x_vel = -dvd_x_vel

        if (dvd_y + dvd_image.height) >= HEIGHT:
            dvd_y_vel = -dvd_y_vel
        if dvd_y <= 0:
            dvd_y_vel = -dvd_y_vel

        dvd_y += dvd_y_vel

        # ------ DRAWING TO SCREEN
        screen.fill(BLACK)
        pygame.draw.rect(
            screen, (140, 255, 140), (WIDTH // 2, HEIGHT // 2, WIDTH // 2, HEIGHT // 2)
        )
        pygame.draw.rect(
            screen, WHITE, (WIDTH // 4, HEIGHT // 4, WIDTH // 2, HEIGHT // 2)
        )
        for i in range(5):
            pygame.draw.aaline(
                screen,
                WHITE,
                (25 + (i * 10), 150 + (i * 10)),
                (175 + (i * 10), 15 + (i * 10)),
                width=3,
            )
        pygame.draw.circle(screen, BLUE, (100, 500), 40)
        pygame.draw.ellipse(screen, GREY, (300, 900, 300, 900))

        # draw the dvd image
        screen.blit(dvd_image, (dvd_x, dvd_y))
        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

    pygame.quit()


if __name__ == "__main__":
    main()
