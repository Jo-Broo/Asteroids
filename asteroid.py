from constants import *
from circleShape import *
import random
import math

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        self.rotation_speed = 0
        self.points = [] # relative punkte zum Asteroiden Mittelpunkt
        for i in range(ASTEROID_EDGES):
            angle = 2 * math.pi * i / ASTEROID_EDGES
            r = radius + random.uniform(-20, 20)
            px = r * math.cos(angle)
            py = r * math.sin(angle)
            self.points.append((px, py))
        super().__init__(x,y,radius)
        

    def draw(self, screen):
        angle_rad = math.radians(self.rotation)  # rotation in Grad
        cos_a = math.cos(angle_rad)
        sin_a = math.sin(angle_rad)

        abs_points = [] # absoluten Punkte auf dem Bildschirm
        for px, py in self.points:
            x = px * cos_a - py * sin_a
            y = px * sin_a + py * cos_a
            abs_points.append((self.position.x + x, self.position.y + y)) 

        pygame.draw.polygon(screen,"white",abs_points,LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)
        self.rotation += (self.rotation_speed * dt)
        self.rotation %= 360
        self.check_offscreen()

    def split(self):
        self.kill()

        if self.radius < ASTEROID_MIN_RADIUS:
            return
        
        angle = random.uniform(20,50)

        scale = 1.2
        angle_a = self.velocity.rotate(angle) * scale
        angle_b = self.velocity.rotate(-angle) * scale

        radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_a = Asteroid(self.position.x,self.position.y,radius)
        asteroid_a.velocity = angle_a
        asteroid_a.rotation_speed = random.uniform(-ASTEROID_ROTATION_SPEED,ASTEROID_ROTATION_SPEED)

        asteroid_b = Asteroid(self.position.x,self.position.y,radius)
        asteroid_b.velocity = angle_b
        asteroid_b.rotation_speed = random.uniform(-ASTEROID_ROTATION_SPEED,ASTEROID_ROTATION_SPEED)
