class HealthBar:
    def __init__(self, assets):
        self.font = assets.health_font

    def draw(self, window, yellow_health, red_health):
        yellow_text = self.font.render(
            f"Yellow Health: {yellow_health}", True, (255, 255, 255)
        )

        red_text = self.font.render(
            f"Red Health: {red_health}", True, (255, 255, 255)
        )

        window.blit(yellow_text, (10, 10))
        window.blit(red_text, (580, 10))