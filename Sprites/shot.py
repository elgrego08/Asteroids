import pygame
from Sprites.circleshape import CircleShape
from Logic.constants import LINE_WIDTH, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS, LINE_WIDTH)
        
    
    def update(self, dt):
        self.position += (self.velocity * dt)