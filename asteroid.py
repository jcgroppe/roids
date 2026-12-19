from circleshape import CircleShape
from constants import *
import pygame
import random
from logger import log_state, log_event

class Asteroid(CircleShape):  
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)  

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split") 
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        temp_angle =random.uniform(20.0, 50.0)
        a1.velocity = self.velocity.rotate(temp_angle) * 1.2
        a2.velocity = self.velocity.rotate(-temp_angle) * 1.2
