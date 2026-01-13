import pygame
from constants import *

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
        self.rotation = 0

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self,other,screen = None):
        distance = self.position.distance_to(other.position)

        if screen:
            pygame.draw.line(screen,"green",self.position,other.position,LINE_WIDTH)

        if distance <= (self.radius + other.radius):
            return True
        return False
    
    def check_offscreen(self):
        """
        Prüft, ob das Objekt endgültig außerhalb des Bildschirms ist.
        Berücksichtigt den Radius, damit die Kante zählt.
        Entfernt es sofort, wenn es einmal sichtbar war und nun vollständig weg ist.
        """
        # Prüfe, ob Objekt innerhalb des Bildschirms sichtbar war
        if not hasattr(self, "has_entered_screen"):
            self.has_entered_screen = False

        if (0 <= self.position.x <= SCREEN_WIDTH and
            0 <= self.position.y <= SCREEN_HEIGHT):
            self.has_entered_screen = True

        # Wenn einmal sichtbar und jetzt komplett draußen → löschen
        if self.has_entered_screen:
            if (self.position.x + self.radius < 0 or
                self.position.x - self.radius > SCREEN_WIDTH or
                self.position.y + self.radius < 0 or
                self.position.y - self.radius > SCREEN_HEIGHT):
                self.kill()
