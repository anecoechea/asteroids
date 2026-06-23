import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += (self.velocity * dt)
    
    def split(self):
        temp_asteroid = self
        self.kill()
        log_event("asteroid_split")
        angle = random.uniform(20.0, 50.0)
        new_vec = temp_asteroid.velocity.rotate(angle)
        sec_vec = temp_asteroid.velocity.rotate(angle) * -1
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(temp_asteroid.position.x, temp_asteroid.position.y, new_radius)
        asteroid_two = Asteroid(temp_asteroid.position.x, temp_asteroid.position.y, new_radius)
        asteroid_one.velocity = new_vec * 1.2
        asteroid_two.velocity = sec_vec * 1.2

        
