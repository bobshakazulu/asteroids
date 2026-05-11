import pygame,sys
from constants import *
from logger import log_state, log_event
from player import *
from asteroidfield import AsteroidField
from asteroid import *
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    shots = pygame.sprite.Group()
    Shot.containers = (shots,drawable,updatable)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    
    AsteroidField.containers = (updatable,)
    asteroidfield = AsteroidField()
    while True:
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                return
        log_state()
         # 1. Update state
        dt = clock.tick(60)/1000
        updatable.update(dt)

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            

         # 2. Draw everything
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
        
         # 3. Refresh display
        pygame.display.flip()
        
        
        
        

if __name__ == "__main__":
    main()
