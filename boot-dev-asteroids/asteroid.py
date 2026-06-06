import pygame
from circleshape import CircleShape
import constants
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen,
                           "white",
                           self.position,
                           self.radius,
                           constants.LINE_WIDTH)
        
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angle = random.uniform(20,50)
            split_asteroid1 = Asteroid(self.position[0], 
                                       self.position[1], 
                                       self.radius / 2)
            split_asteroid2 = Asteroid(self.position[0], 
                                       self.position[1], 
                                       self.radius / 2)
            split_asteroid1.velocity = pygame.Vector2.rotate(self.velocity, new_angle) * 1.2
            split_asteroid2.velocity = pygame.Vector2.rotate(self.velocity, -new_angle) * 1.2
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS




