# Snow!
# Author:
# Date: 4 May 2026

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
WIDTH = 800
HEIGHT = 600
SIZE = (WIDTH, HEIGHT)


class Snow(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # initial velocity
        self.y_vel = random.randrange(1, 6)

        # self.image = pygame.Surface((self.y_vel, self.y_vel))
        # bigger snow moves faster, creating the illusion of parallax

        # alternatively, complete randomness (looks a lot more natural)
        self.size = random.randrange(1, 4)
        self.image = pygame.Surface((self.size, self.size))

        self.image.fill(WHITE)
        self.rect = self.image.get_rect()

        # set the initial x and y coords
        self.rect.centerx = random.randrange(0, WIDTH + 1)
        self.rect.centery = random.randrange(0, HEIGHT + 1)

    def update(self):
        """move snow down and reset position after reaching the bottom"""
        self.rect.y += self.y_vel

        if self.rect.y > HEIGHT:
            self.rect.centerx = random.randrange(0, WIDTH + 1)
            self.rect.centery = random.randrange(-20, 0)


def main():
    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Snowscape")

    # Variables
    done = False
    clock = pygame.time.Clock()

    # Snow variables

    # sprites
    snow = Snow()
    all_sprites = pygame.sprite.Group()
    for i in range(500):
        all_sprites.add(Snow())

    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # ------ GAME LOGIC
        all_sprites.update()
        # ------ DRAWING TO SCREEN
        screen.fill(BLACK)

        all_sprites.draw(screen)

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

    pygame.quit()


if __name__ == "__main__":
    main()
