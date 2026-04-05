from Sprites.text import Text
import pygame


class Timer(Text):
    def __init__(self, x, y, font):
        super().__init__(x, y, font)

        self.position = pygame.Vector2(x, y)
        self.font = font
        self.timer = 0
        self.add_timer(0)

    def update(self, dt):
        pass

    def add_timer(self, dt):
        self.timer += dt
        self.image, self.rect = self.font.render(f"Timer: {self.timer:03.0f}", "White")
        self.rect.topright = (self.position.x, self.position.y)

    def draw(self, screen):
        screen.blit(self.image, self.rect)