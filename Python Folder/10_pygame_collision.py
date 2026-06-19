# pygame collision
# Author: sarah wang
# Date: may 7 2026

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

NUM_BLOCKS = 50


class Block(pygame.sprite.Sprite):
    def __init__(self, color: tuple[int, int, int]):
        super().__init__()

        self.image = pygame.Surface((20, 7))
        self.image.fill(color)

        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(0, WIDTH - self.rect.width)
        self.rect.y = random.randrange(0, HEIGHT - self.rect.height)


class Player(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.image = pygame.image.load("Data/mario-sprite.png")
        self.image = pygame.transform.scale_by(self.image, 0.1)

        self.rect = self.image.get_rect()

        self.score = 0

    def update(self):
        # mario moves around with the mouse
        cur_pos = pygame.mouse.get_pos()
        self.rect.centerx = cur_pos[0]
        self.rect.centery = cur_pos[1]


def main():
    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Your Title Here")

    # Variables
    done = False
    clock = pygame.time.Clock()

    # a bunch of sprite groups
    all_sprites = pygame.sprite.Group()
    block_sprites = pygame.sprite.Group()

    # populate sprite groups
    for _ in range(NUM_BLOCKS):
        block = Block(GREEN)
        all_sprites.add(block)
        block_sprites.add(block)

    # add player sprite
    player = Player()
    all_sprites.add(player)

    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # ------ GAME LOGIC
        all_sprites.update()

        # collision between player and blocks
        blocks_collided = pygame.sprite.spritecollide(player, block_sprites, True)

        for _ in blocks_collided:
            player.score += 1
            print(player.score)

        if not block_sprites:
            for _ in range(NUM_BLOCKS):
                block = Block(GREEN)
                all_sprites.add(block)
                block_sprites.add(block)

        # ------ DRAWING TO SCREEN
        screen.fill(WHITE)
        all_sprites.draw(screen)

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

    pygame.quit()


if __name__ == "__main__":
    main()
