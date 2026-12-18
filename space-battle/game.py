import pygame

from settings import *
from player import Player
from healthbar import HealthBar


class Game:
    def __init__(self, window, assets, mode="original"):
        self.mode = mode
        self.best = [0, 0]
        self.window = window
        self.assets = assets
        self.running = True

        self.border = pygame.Rect(WIDTH // 2 - 5, 0, 10, HEIGHT)

        self.health_bar = HealthBar(assets)

        self.create_players()

    def create_players(self):

        yellow_controls = {
            "left": pygame.K_a,
            "right": pygame.K_d,
            "up": pygame.K_w,
            "down": pygame.K_s,
            "shoot": pygame.K_q
        }

        red_controls = {
            "left": pygame.K_LEFT,
            "right": pygame.K_RIGHT,
            "up": pygame.K_UP,
            "down": pygame.K_DOWN,
            "shoot": pygame.K_m
        }

        self.yellow = Player(
            100,
            HEIGHT // 2,
            self.assets.yellow_ship,
            yellow_controls,
            STARTING_HEALTH,
        )

        self.red = Player(
            WIDTH - 160,
            HEIGHT // 2,
            self.assets.red_ship,
            red_controls,
            STARTING_HEALTH,
        )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif event.key == pygame.K_q:
                    self.yellow.shoot()

                elif event.key == pygame.K_m:
                    self.red.shoot()

                elif event.key == pygame.K_r:

                    if self.get_winner():
                        self.create_players()

    def update(self):

        keys = pygame.key.get_pressed()

        self.yellow.move(keys, (0, self.border.left))
        self.red.move(keys, (self.border.right, WIDTH))

        self.yellow.update_bullets(self.red)
        self.red.update_bullets(self.yellow)

    def draw(self):

        self.window.fill((12, 42, 108) if self.mode == "blue" else (0, 0, 0))

        pygame.draw.rect(self.window, WHITE, self.border)

        self.yellow.draw(self.window)
        self.red.draw(self.window)

        self.health_bar.draw(
            self.window,
            self.yellow.health,
            self.red.health,
        )

        winner = self.get_winner()

        if winner:

            for index, pilot in enumerate((self.yellow, self.red)):
                self.best[index] = max(self.best[index], pilot.health)
            score = self.assets.health_font.render(
                f"Best remaining HP   Yellow {self.best[0]}   Red {self.best[1]}", True, WHITE)
            self.window.blit(score, score.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 92)))
            winner_text = self.assets.winner_font.render(
                winner,
                True,
                WHITE,
            )

            restart_text = self.assets.health_font.render(
                "Press R to Restart",
                True,
                WHITE,
            )

            self.window.blit(
                winner_text,
                (
                    WIDTH // 2 - winner_text.get_width() // 2,
                    HEIGHT // 2 - 50,
                ),
            )

            self.window.blit(
                restart_text,
                (
                    WIDTH // 2 - restart_text.get_width() // 2,
                    HEIGHT // 2 + 20,
                ),
            )

        pygame.display.update()

    def get_winner(self):

        if self.yellow.health <= 0:
            return "Red Wins!"

        if self.red.health <= 0:
            return "Yellow Wins!"

        return None

    def run(self):

        clock = pygame.time.Clock()

        while self.running:

            clock.tick(FPS * 2 if self.mode == "fast" else FPS)

            self.handle_events()

            if self.get_winner() is None:
                self.update()

            self.draw()