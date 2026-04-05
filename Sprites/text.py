import pygame

class Text(pygame.sprite.Sprite):
    def __init__(self, x, y, font):

        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.font = font
    
    def update(self, dt):
        pass

    