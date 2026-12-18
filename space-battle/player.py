import pygame
from bullet import Bullet
from settings import (
    PLAYER_SPEED,
    MAX_BULLETS,
    HEIGHT,
    RED,
    YELLOW,
)


class Player:
    def __init__(self, x, y, image, controls, health):
        self.rect = image.get_rect(topleft=(x, y))
        self.image = image
        self.controls = controls
        self.health = health
        self.bullets = []

    def move(self, keys, border):
        if keys[self.controls["left"]] and self.rect.left > border[0]:
            self.rect.x -= PLAYER_SPEED

        if keys[self.controls["right"]] and self.rect.right < border[1]:
            self.rect.x += PLAYER_SPEED

        if keys[self.controls["up"]] and self.rect.top > 0:
            self.rect.y -= PLAYER_SPEED

        if keys[self.controls["down"]] and self.rect.bottom < HEIGHT:
            self.rect.y += PLAYER_SPEED

    def shoot(self):
        print("Shoot button pressed!")

        if len(self.bullets) >= MAX_BULLETS:
            return

        # Yellow Player
        if self.controls["shoot"] == pygame.K_q:
            bullet = Bullet(
                self.rect.right,
                self.rect.centery,
                1,
                YELLOW,
            )

        # Red Player
        else:
            bullet = Bullet(
                self.rect.left - 20,
                self.rect.centery,
                -1,
                RED,
            )

        self.bullets.append(bullet)

    def update_bullets(self, enemy):
        for bullet in self.bullets[:]:
            bullet.move()

            if bullet.hit(enemy):
                enemy.health -= 1
                self.bullets.remove(bullet)

            elif bullet.off_screen():
                self.bullets.remove(bullet)

    def draw(self, window):
        window.blit(self.image, self.rect)

        for bullet in self.bullets:
            bullet.draw(window)