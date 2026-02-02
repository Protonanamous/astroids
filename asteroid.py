import pygame
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            (int(self.position.x), int(self.position.y)),
            int(self.radius),
            LINE_WIDTH,
        )

    def update(self, dt):
        # move in a straight line at constant speed
        self.position += self.velocity * dt

    def split(self):
        # remove this asteroid
        self.kill()

        # small asteroids just disappear
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # log the split event
        log_event("asteroid_split")

        # choose a random angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # rotate velocity to get new directions
        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)

        # new radius for the split asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2
