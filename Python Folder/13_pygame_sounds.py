# Pygame Sounds - Shoot 'em Up
# Author: Sarah Wang
# Date: 25 May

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
BG_COLOUR = (0, 139, 248)

# CONSTANTS
WIDTH = 800
HEIGHT = 600
SIZE = (WIDTH, HEIGHT)

NUM_INITIAL_ENEMIES = 5


class Player(pygame.sprite.Sprite):
    def __init__(self):
        """Player"""
        super().__init__()

        self.image = pygame.Surface((25, 15))
        self.image.fill(WHITE)

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 30

    def update(self):
        """Moving the player with the mouse x"""
        mouse_pos_x = pygame.mouse.get_pos()[0]
        self.rect.centerx = mouse_pos_x


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int):
        """Create a bullet at given x and y"""
        super().__init__()

        self.image = pygame.Surface((3, 7))
        self.image.fill(RED)

        # Initial location and given x and y
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y

        self.y_vel = -1

    def update(self):
        """Moves from bottom to top"""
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
    pygame.display.set_caption("Shoot 'em Up")

    # Variables
    done = False
    clock = pygame.time.Clock()

    # --- BGM
    pygame.mixer.music.load("Data/bgm.mp3")

    # --- Sounds
    laser_sound = pygame.mixer.Sound("Data/laser.mp3")
    explosion_sound = pygame.mixer.Sound("Data/explosion.mp3")

    # ---- Sprite Groups
    all_sprites = pygame.sprite.Group()
    bullet_sprites = pygame.sprite.Group()
    enemy_sprites = pygame.sprite.Group()

    # Create Enemies
    for i in range(NUM_INITIAL_ENEMIES):
        enemy = Enemy(30, 30 + i * 35)
        enemy_sprites.add(enemy)
        all_sprites.add(enemy)

    player = Player()
    all_sprites.add(player)

    pygame.mixer.music.play(loops=-1, fade_ms=1000)
    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                # check if mouse button is LEFT
                if pygame.mouse.get_pressed()[0]:
                    # create a bullet where player is
                    player_x = player.rect.centerx
                    player_y = player.rect.top
                    bullet = Bullet(player_x, player_y)
                    all_sprites.add(bullet)
                    bullet_sprites.add(bullet)
                    laser_sound.play()

        # ------ GAME LOGIC
        all_sprites.update()

        for bullet in bullet_sprites:
            # Collision between bullet and enemy
            enemies_collided = pygame.sprite.spritecollide(bullet, enemy_sprites, True)
            if enemies_collided:
                explosion_sound.play()
            # If any bullet leaves the screen or touches enemy
            # Remove bullet from game
            if enemies_collided or bullet.rect.bottom < 0:
                bullet_sprites.remove(bullet)
                all_sprites.remove(bullet)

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
