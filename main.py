import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    theplayer = Player(x, y)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    field = AsteroidField()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)


    

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if theplayer.collides_with(asteroid):
                print("Game over!")
                sys.exit()
        for a_asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(a_asteroid):
                    shot.kill()
                    result = a_asteroid.split()
                    if result == None:
                        pass
                    else:
                        new_asteroid_1, new_asteroid_2 = result

        for new_draw in drawable:
            new_draw.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        
        


if __name__ == "__main__":
    main()
