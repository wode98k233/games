import pygame
import random
from .constants import SCREEN_WIDTH, SCREEN_HEIGHT, NEON_YELLOW, NEON_CYAN

class Collectible:
    def __init__(self, x, y, size, color, speed):
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.speed = speed
        self.rotation = 0
        self.rotation_speed = random.uniform(2, 4)
        self.collected = False
        
    def update(self):
        self.x -= self.speed
        self.rotation += self.rotation_speed
        
    def draw(self, screen):
        pass
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def is_off_screen(self):
        return self.x + self.size < 0


class Crystal(Collectible):
    def __init__(self, speed):
        size = 30
        x = SCREEN_WIDTH
        y = random.randint(50, SCREEN_HEIGHT - 50 - size)
        super().__init__(x, y, size, NEON_YELLOW, speed)
        self.glow_phase = 0
        
    def update(self):
        super().update()
        self.glow_phase = (self.glow_phase + 0.1) % (2 * 3.14159)
        
    def draw(self, screen):
        glow_intensity = 40 + int(20 * abs(pygame.math.Vector2(1, 0).rotate_deg(self.rotation).y))
        
        glow = pygame.Surface((self.size + 25, self.size + 25), pygame.SRCALPHA)
        pygame.draw.polygon(glow, (*self.color, glow_intensity),
                           [(glow.get_width() // 2, 0),
                            (glow.get_width(), glow.get_height() // 2),
                            (glow.get_width() // 2, glow.get_height()),
                            (0, glow.get_height() // 2)])
        screen.blit(glow, (self.x - 12, self.y - 12))
        
        center_x = self.x + self.size // 2
        center_y = self.y + self.size // 2
        radius = self.size // 2
        
        pygame.draw.polygon(screen, self.color,
                           [(center_x, center_y - radius),
                            (center_x + radius, center_y),
                            (center_x, center_y + radius),
                            (center_x - radius, center_y)])
        
        highlight = (255, 255, 200)
        pygame.draw.polygon(screen, highlight,
                           [(center_x - 2, center_y - radius + 8),
                            (center_x + 4, center_y - 2),
                            (center_x - 2, center_y + 2)])


class Rune(Collectible):
    def __init__(self, speed):
        size = 28
        x = SCREEN_WIDTH
        y = random.randint(50, SCREEN_HEIGHT - 50 - size)
        super().__init__(x, y, size, NEON_CYAN, speed)
        self.pulse_phase = 0
        
    def update(self):
        super().update()
        self.pulse_phase = (self.pulse_phase + 0.15) % (2 * 3.14159)
        
    def draw(self, screen):
        pulse = 50 + int(30 * abs(pygame.math.Vector2(1, 0).rotate_rad(self.pulse_phase).x))
        
        glow = pygame.Surface((self.size + 20, self.size + 20), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*self.color, pulse),
                          (glow.get_width() // 2, glow.get_height() // 2),
                          self.size // 2 + 5)
        screen.blit(glow, (self.x - 10, self.y - 10))
        
        center_x = self.x + self.size // 2
        center_y = self.y + self.size // 2
        radius = self.size // 2
        
        pygame.draw.circle(screen, self.color, (center_x, center_y), radius, 3)
        
        font_color = (255, 255, 255)
        symbols = ['✧', '⬡', '◎', '◇']
        pygame.draw.circle(screen, font_color, (center_x, center_y), 4)
        pygame.draw.circle(screen, (255, 255, 255), (center_x, center_y), 2)
