import pygame
from settings import (
    BULLET_WIDTH,
    BULLET_HEIGHT,
    BULLET_SPEED,
    WIDTH
)


class Bullet:
    def __init__(self, x, y, direction, color):
        self.rect = pygame.Rect(x, y, BULLET_WIDTH, BULLET_HEIGHT)
        self.direction = direction
        self.color = color

    def move(self):
        self.rect.x += self.direction * BULLET_SPEED

    def draw(self, window):
        pygame.draw.rect(window, self.color, self.rect)

    def off_screen(self):
        return self.rect.right < 0 or self.rect.left > WIDTH

    def hit(self, player):
        return self.rect.colliderect(player.rect)