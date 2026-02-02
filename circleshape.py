import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # Only pass containers to the Sprite initializer when it's set and not None
        containers = getattr(self, "containers", None)
        if containers:
            super().__init__(containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        """Return True if this circle collides with another CircleShape."""
        if other is None:
            return False
        # use Vector2.distance_to for distance between centers
        distance = self.position.distance_to(other.position)
        return distance <= (self.radius + other.radius)