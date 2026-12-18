import os
import pygame
from settings import (
    SHIP_WIDTH,
    SHIP_HEIGHT,
    FONT_SIZE,
    WINNER_FONT_SIZE,
)


class Assets:
    def __init__(self):
        pygame.font.init()

        folder = os.path.join(os.path.dirname(__file__), "assets")

        # Yellow Ship
        self.yellow_ship = pygame.transform.rotate(
            pygame.transform.scale(
                pygame.image.load(
                    os.path.join(folder, "spaceship_yellow.png")
                ).convert_alpha(),
                (SHIP_WIDTH, SHIP_HEIGHT),
            ),
            270,
        )

        # Red Ship
        self.red_ship = pygame.transform.rotate(
            pygame.transform.scale(
                pygame.image.load(
                    os.path.join(folder, "spaceship_red.png")
                ).convert_alpha(),
                (SHIP_WIDTH, SHIP_HEIGHT),
            ),
            90,
        )

        self.health_font = pygame.font.SysFont(
            "Arial",
            FONT_SIZE,
        )

        self.winner_font = pygame.font.SysFont(
            "Arial",
            WINNER_FONT_SIZE,
        )