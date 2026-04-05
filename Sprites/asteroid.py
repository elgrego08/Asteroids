import pygame
import random
from Sprites.circleshape import CircleShape
from Logic.constants import PLAYER_RADIUS, LINE_WIDTH, ASTEROID_MIN_RADIUS, COLOURS
from Logic.logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.colour = random.choice(COLOURS)

    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand = random.uniform(20,50)
        new_1 = self.velocity.rotate(rand)
        new_2 = self.velocity.rotate(-rand)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first = Asteroid(self.position.x, self.position.y, new_radius)
        second = Asteroid(self.position.x, self.position.y, new_radius)
        first.velocity = new_1 * 1.2
        second.velocity = new_2 * 1.2