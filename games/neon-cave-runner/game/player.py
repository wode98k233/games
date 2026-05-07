import pygame
from .constants import PLAYER_SIZE, PLAYER_SPEED, PLAYER_X_POSITION, SCREEN_HEIGHT, NEON_CYAN, NEON_PINK

class Player:
    def __init__(self):
        self.x = PLAYER_X_POSITION
        self.y = SCREEN_HEIGHT // 2
        self.size = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.color_index = 0
        self.colors = [NEON_CYAN, NEON_PINK]
        
    def update(self, keys):
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
            
        if self.y < 0:
            self.y = 0
        if self.y > SCREEN_HEIGHT - self.size:
            self.y = SCREEN_HEIGHT - self.size
            
        self.color_index = (self.color_index + 1) % len(self.colors)
        
    def draw(self, screen):
        color = self.colors[self.color_index]
        
        glow_surface = pygame.Surface((self.size + 20, self.size + 20), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (*color, 50), 
                          (glow_surface.get_width() // 2, glow_surface.get_height() // 2), 
                          self.size // 2 + 5)
        screen.blit(glow_surface, (self.x - 10, self.y - 10))
        
        pygame.draw.circle(screen, color, 
                          (self.x + self.size // 2, self.y + self.size // 2), 
                          self.size // 2)
        
        inner_color = (255, 255, 255)
        pygame.draw.circle(screen, inner_color,
                          (self.x + self.size // 2, self.y + self.size // 2),
                          self.size // 4)
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
