import pygame
import random
from logger import *
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid and we're done"
        else:
            log_event("asteroid_split")
            new_direction = random.uniform(20, 50)
            new_velocity1 = self.velocity.rotate(new_direction)
            new_velocity2 = self.velocity.rotate(-new_direction)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid1.velocity = new_velocity1 * 1.2
            asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
            asteroid2.velocity = new_velocity2 * 1.2