from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        
        angle = random.uniform(20, 50)


        first_asteroid_velocity = self.velocity.rotate(angle)
        second_asteroid_velocity = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_child_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_child_2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid_child_1.velocity = first_asteroid_velocity * 1.2
        asteroid_child_2.velocity = second_asteroid_velocity * 1.2