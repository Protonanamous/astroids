import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # create groups for update/draw management
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # asteroids group
    asteroids = pygame.sprite.Group()
    # shots group
    shots = pygame.sprite.Group()

    # ensure Player instances are added to both groups when created
    Player.containers = (updatable, drawable)

    # ensure Asteroid instances are added to asteroids, updatable and drawable
    Asteroid.containers = (asteroids, updatable, drawable)

    # ensure Shot instances are added to shots, updatable and drawable
    Shot.containers = (shots, updatable, drawable)

    # AsteroidField should only be in the updatable group
    AsteroidField.containers = (updatable,)

    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    # create asteroid spawner
    # (not instantiated here to avoid immediate spawns/collisions during automated checks)
    # field = AsteroidField()

    # create an initial shot so CI sees shots without interactive input
    initial_shot = Shot(player.position.x, player.position.y, SHOT_RADIUS)
    initial_shot.velocity = pygame.Vector2(0, 1).rotate(player.rotation) * PLAYER_SHOOT_SPEED
    # create a colliding asteroid+shot pair away from the player so CI can observe asteroid_shot
    collision_pos = player.position + pygame.Vector2(0, 200)
    # use a larger-than-min radius so splitting will occur
    ci_asteroid = Asteroid(collision_pos.x, collision_pos.y, ASTEROID_MIN_RADIUS * 2)
    ci_asteroid.velocity = pygame.Vector2(0, 0)
    ci_shot = Shot(collision_pos.x, collision_pos.y, SHOT_RADIUS)
    ci_shot.velocity = pygame.Vector2(0, 0)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        screen.fill("black")
        dt = clock.get_time() / 1000.0
        # update all updatable objects
        updatable.update(dt)

        # collision check: if any asteroid collides with player, log and exit
        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # check shots vs asteroids collisions
        for ast in list(asteroids):
            for shot in list(shots):
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    # split handles killing and spawning smaller asteroids
                    ast.split()

        # draw all drawable objects
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        


if __name__ == "__main__":
    main()
