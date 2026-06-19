# Shoot 'em Up
# Author: Sarah
# Date: may 11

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
BG_COLOUR = (34, 92, 186)

# CONSTANTS
WIDTH = 800
HEIGHT = 600
SIZE = (WIDTH, HEIGHT)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        """Player"""
        super().__init__()

        self.image = pygame.Surface((25, 15))
        self.image.fill(WHITE)

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 30

        self.lives = 3

    def update(self):
        """mmoving the player with the mouse"""
        mouse_pos_x = pygame.mouse.get_pos()[0]
        self.rect.centerx = mouse_pos_x


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int) -> None:
        """create a bullet at given x and y"""
        super().__init__()

        self.image = pygame.Surface((10, 25))
        self.image.fill(RED)

        # iitial location at given x and y
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y

        # going from bottom to top is negative
        self.y_vel = -10

    def update(self):
        """moves from bottom to top"""
        self.rect.y += self.y_vel


class Enemy_bullet(Bullet):
    def __init__(self, x: int, y: int) -> None:

        super().__init__(x, y)
        self.image = pygame.Surface((10, 25))
        self.image.fill(GREEN)

        # iitial location at given x and y
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.y_vel = 10

    def update(self):
        self.rect.y += self.y_vel


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int):
        """Spawn enemy at given x and y"""
        super().__init__()

        self.image = pygame.image.load("Data/shmup-enemy.png")
        self.image = pygame.transform.scale_by(self.image, 0.1)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.x_vel = 2

    def update(self):
        """Move horizontally"""
        self.rect.x += self.x_vel


def main():
    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Shoot 'Em Up")

    # Variables
    done = False
    clock = pygame.time.Clock()

    # ---- Sprite Groups
    all_sprites = pygame.sprite.Group()
    bullet_sprites = pygame.sprite.Group()
    enemy_sprites = pygame.sprite.Group()
    enemybullet_sprites = pygame.sprite.Group()

    for i in range(2):
        enemy = Enemy(30 + i * 30, 30)
        enemy_sprites.add(enemy)
        all_sprites.add(enemy)

    player = Player()
    all_sprites.add(player)

    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                # check if mouse button is LEFT:
                if pygame.mouse.get_pressed()[0]:
                    # create a bullet where player is
                    playerx = player.rect.centerx
                    playery = player.rect.top
                    bullet = Bullet(playerx, playery)
                    all_sprites.add(bullet)
                    bullet_sprites.add(bullet)

        if random.randrange(0, 20) == 1:
            if enemy_sprites:
                enemy_choice = list(enemy_sprites)[
                    random.randrange(0, len(enemy_sprites))
                ]
                enemybullet = Enemy_bullet(
                    enemy_choice.rect.centerx, enemy_choice.rect.bottom + 5
                )
                all_sprites.add(enemybullet)
                enemybullet_sprites.add(enemybullet)

        # ------ GAME LOGIC
        all_sprites.update()
        player_collided = pygame.sprite.spritecollide(player, enemybullet_sprites, True)
        # bullet_collided = pygame.sprite.spritecollide(
        #     enemy_sprites, bullet_sprites, True
        # )
        for _ in player_collided:
            player.lives -= 1
            print(player.lives)

        # If any bullet leaves the screen
        for bullet in bullet_sprites:
            enemies_collided = pygame.sprite.spritecollide(bullet, enemy_sprites, True)
            if bullet.rect.bottom < 0 or bullet.rect.top > HEIGHT or enemies_collided:
                bullet_sprites.remove(bullet)
                all_sprites.remove(bullet)

        for enemy in enemy_sprites:
            if enemy.rect.left < 0 or enemy.rect.right > WIDTH:
                enemy.x_vel = -enemy.x_vel

        # ------ DRAWING TO SCREEN
        screen.fill(BG_COLOUR)
        all_sprites.draw(screen)

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

    pygame.quit()


if __name__ == "__main__":
    main()
