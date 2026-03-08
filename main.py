import pygame
import sys

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT

from logger import log_state
from logger import log_event

from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    af = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            updatable.update(dt)
            for i in asteroids:
                if i.collides_with(player) == True:
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            for i in asteroids:
                for i_2 in shots:
                    if i.collides_with(i_2) == True:
                        log_event("asteroid_shot")
                        i.split()
                        i_2.kill()
            for i in drawable:
                i.draw(screen)
            pygame.display.flip()
            if event.type == pygame.QUIT:
                return
        clock.tick(60)
        dt = clock.tick(60) / 1000
    


if __name__ == "__main__":
    main()
