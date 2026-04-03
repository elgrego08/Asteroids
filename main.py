import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event  

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
       
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #The Group class is a container that holds and manages multiple game objects.
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()   
    shots = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (drawable, updatable, shots)

    #This creates a player class instance at the centre of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    #Game loop

    #Alwyas true so creates infinite loop
    while True:

        log_state()     #just for boot.dev checksaa

        for event in pygame.event.get():    #if x pressed in window game closes
            if event.type == pygame.QUIT:
                return

        #updating every tick
        updatable.update(dt)

        #check for collision - asteroid + player
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()    
        
        for s in shots:
            for a in asteroids:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
                

        #drawing every tick
        screen.fill("black")
        for object in drawable:
            object.draw(screen)

        #screen refresh
        pygame.display.flip()

        #move clock forward/calc seconds
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
