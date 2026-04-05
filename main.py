import pygame, sys
from Logic.constants import SCREEN_HEIGHT, SCREEN_WIDTH, OUTER_SCREEN_HEIGHT, OUTER_SCREEN_WIDTH, GAME_FONT
from Logic.logger import log_state
from Sprites.player import Player
from Sprites.shot import Shot
from Sprites.scoreboard import Scoreboard
from Sprites.timer import Timer
from Sprites.asteroid import Asteroid
from Logic.asteroidfield import AsteroidField
from Logic.logger import log_event  

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    pygame.display.set_caption("ASTEROIDS")
       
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
    Scoreboard.containers = (drawable, updatable)
    Timer.containers = (drawable, updatable)

    #This creates a player class instance at the centre of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #This instansiates the asteroid field logic (?)
    asteroid_field = AsteroidField()
    
    #Creating score display (top left) and game timer (top right)
    score_display = Scoreboard(10, 10, GAME_FONT)
    timer = Timer(SCREEN_WIDTH - 10, 10, GAME_FONT)

    #Game loop
 
    #Alwyas true so creates infinite loop
    while True:

        log_state()     #just for boot.dev checks

        for event in pygame.event.get():    #if x pressed in window game closes
            if event.type == pygame.QUIT:
                return
            

        #updating everything that is in updateable container every tick
        updatable.update(dt)

        #check for collision - asteroid + player
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                print(f"Your score was: {score_display.score}")
                print(f"You lasted {timer.timer:.0f} seconds")
                sys.exit()
               
        
        #check for collision - shot + asteroid, kill shot out of bounds
        for s in shots:
            for a in asteroids:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
                    score_display.add_score(50)
            
            if not (0 <= s.position.x <= OUTER_SCREEN_WIDTH) or not (0 <= s.position.y <= OUTER_SCREEN_HEIGHT):
                s.kill()

        #player/asteroid wrap around logic for going off screen (can use modulo for cleaner code)
        if player.position.x < -player.radius:
            player.position.x = SCREEN_WIDTH + player.radius
        if player.position.x > SCREEN_WIDTH + player.radius:
            player.position.x = -player.radius
        if player.position.y < -player.radius:
            player.position.y = SCREEN_HEIGHT + player.radius
        if player.position.y > SCREEN_HEIGHT + player.radius:
            player.position.y = -player.radius
        
        for a in asteroids:
             if a.position.x < -a.radius:
                a.position.x = SCREEN_WIDTH + a.radius
             if a.position.x > SCREEN_WIDTH + a.radius:
                a.position.x = -a.radius
             if a.position.y < -a.radius:
                a.position.y = SCREEN_HEIGHT + a.radius
             if a.position.y > SCREEN_HEIGHT + a.radius:
                a.position.y = -a.radius


        #drawing every tick
        screen.fill("black")
        for object in drawable: 
            object.draw(screen)

        #screen refresh
        pygame.display.flip()

        #move clock forward/calc seconds
        dt = clock.tick(60) / 1000

        #add one second to timer
        timer.add_timer(dt)

if __name__ == "__main__":
    main()
