from Sprites.text import Text
import pygame


class Scoreboard(Text):
    def __init__(self, x, y, font):
        super().__init__(x, y, font)

        self.position = pygame.Vector2(x, y)
        self.font = font
        self.score = 0
        self.add_score(0)
    
    def update(self, dt):
        pass

    def add_score(self, amount):
        self.score += amount
        self.image, self.rect = self.font.render(f"Score: {self.score}", "White")
        self.rect.topleft = (self.position.x, self.position.y)

    def draw(self, screen):
        screen.blit(self.image, self.rect)