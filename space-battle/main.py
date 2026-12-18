import sys
import pygame

from settings import WIDTH, HEIGHT
from assets import Assets
from game import Game


def main():
    pygame.init()

    window = pygame.display.set_mode((WIDTH, HEIGHT))
    mode = sys.argv[1] if len(sys.argv) > 1 else "original"
    title = "Space Battle 2026" if mode == "2026" else "Space Battle"
    pygame.display.set_caption(title + " - Abdelhakem ElNeklawi")

    assets = Assets()
    game = Game(window, assets, mode)

    game.run()

    pygame.quit()


if __name__ == "__main__":
    main()
