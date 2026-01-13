import pygame
import sys

from constants import *
from player import *
from asteroid import *
from asteroidfield import *

def Asteroids():
    
    pygame.init()
    pygame.font.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,drawable,updatable)

    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    field = AsteroidField()
    points = 0
    running = True

    font = pygame.font.Font('freesansbold.ttf', 32)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        if running:

            screen.fill("black")
            updatable.update(dt)

            for asteroid in asteroids:

                if asteroid.radius < ASTEROID_MIN_RADIUS:
                    asteroid.kill()
                    continue

                if asteroid.collides_with(player):

                    pygame.draw.line(screen,"red",asteroid.position,player.position)

                    #print("Game Over!")
                    #running = False
                
                for shot in shots:
                    if shot.collides_with(asteroid):
                        #print("asteroid_shot")
                        asteroid.split()
                        shot.kill()
                        points += 1
                        break

        for sprite in drawable:
            sprite.draw(screen)

        point_text = font.render("Punkte: "+str(points),True,"white")
        point_rect = point_text.get_rect()
        asteroid_text = font.render("Asteroiden: "+str(len(asteroids)),True,"white")
        asteroid_rect = asteroid_text.get_rect()
        asteroid_rect.y += asteroid_rect.height

        screen.blit(point_text,point_rect)
        screen.blit(asteroid_text,asteroid_rect)

        pygame.display.flip()
        dt = clock.tick(FPS) / 1000
    
if __name__ =="__main__":
    Asteroids()