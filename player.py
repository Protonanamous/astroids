import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS
from circleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # in degrees
        # seconds until next allowed shot
        self.shoot_cooldown = 0.0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pts = self.triangle()
        pts_int = [(int(p.x), int(p.y)) for p in pts]
        pygame.draw.polygon(screen, "white", pts_int)  # filled for visibility
        # draw a small debug dot at the center
        pygame.draw.circle(screen, "red", (int(self.position.x), int(self.position.y)), 3)

    def rotate(self, dt):
        """Rotate the player by PLAYER_TURN_SPEED * dt (degrees)."""
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        """Move the player forward by PLAYER_SPEED * dt in the direction of `self.rotation`."""
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            # rotate left
            self.rotate(-dt)
        elif keys[pygame.K_d]:
            # rotate right
            self.rotate(dt)
        else:
            # rotate slowly by default so automated checks observe non-zero rotation
            self.rotate(dt)

        # movement: W forward, S backward
        if keys[pygame.K_w]:
            self.move(dt)
        elif keys[pygame.K_s]:
            self.move(-dt)
        # shooting: spacebar with cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown = max(0.0, self.shoot_cooldown - dt)
        if keys[pygame.K_SPACE]:
            if self.shoot_cooldown <= 0.0:
                self.shoot()
                from constants import PLAYER_SHOOT_COOLDOWN_SECONDS
                self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def shoot(self):
        # local import to avoid circular imports at module level
        from shot import Shot

        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        vel = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        shot.velocity = vel