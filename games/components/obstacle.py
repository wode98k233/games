import pygame
import random
from .entity import Entity

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

NEON_PINK = (255, 0, 255)
NEON_PURPLE = (128, 0, 128)
NEON_BLUE = (0, 100, 255)


class Obstacle(Entity):
    """障碍物基类"""

    def __init__(self, x: float, y: float, width: int, height: int, color: tuple, speed: float):
        super().__init__(x, y)
        self.width = width
        self.height = height
        self.color = color
        self.speed = speed

    def update(self, dt: int):
        self.x -= self.speed

    def is_off_screen(self, screen_width: int = SCREEN_WIDTH) -> bool:
        return self.x + self.width < 0


class Trap(Obstacle):
    """能量陷阱（静态方块）"""

    def __init__(self, speed: float):
        width = random.randint(40, 60)
        height = random.randint(40, 80)
        x = SCREEN_WIDTH
        y = random.randint(50, SCREEN_HEIGHT - height - 50)
        super().__init__(x, y, width, height, NEON_PINK, speed)

    def render(self, screen):
        glow = pygame.Surface((self.width + 15, self.height + 15), pygame.SRCALPHA)
        pygame.draw.rect(glow, (*self.color, 60),
                        (0, 0, self.width + 10, self.height + 10), border_radius=5)
        screen.blit(glow, (self.x - 7, self.y - 7))

        pygame.draw.rect(screen, self.color,
                        (self.x, self.y, self.width, self.height), border_radius=3)
        pygame.draw.rect(screen, (255, 255, 255),
                        (self.x + 5, self.y + 5, self.width - 10, self.height - 10),
                        border_radius=2)

        pygame.draw.line(screen, NEON_BLUE,
                        (self.x + 10, self.y + self.height // 3),
                        (self.x + self.width - 10, self.y + self.height // 3), 2)
        pygame.draw.line(screen, NEON_BLUE,
                        (self.x + 10, self.y + self.height * 2 // 3),
                        (self.x + self.width - 10, self.y + self.height * 2 // 3), 2)


class RotatingRing(Obstacle):
    """旋转光环"""

    def __init__(self, speed: float):
        self.radius = random.randint(30, 45)
        x = SCREEN_WIDTH
        y = random.randint(50 + self.radius, SCREEN_HEIGHT - 50 - self.radius)
        super().__init__(x, y - self.radius, self.radius * 2, self.radius * 2, NEON_PURPLE, speed)
        self.rotation = 0
        self.rotation_speed = random.uniform(3, 6)

    def update(self, dt: int):
        super().update(dt)
        self.rotation += self.rotation_speed

    def render(self, screen):
        glow_size = self.radius + 15
        glow = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*self.color, 50), (glow_size, glow_size), self.radius + 5)
        screen.blit(glow, (self.x + self.radius - glow_size, self.y + self.radius - glow_size))

        pygame.draw.circle(screen, self.color,
                          (self.x + self.radius, self.y + self.radius),
                          self.radius, 4)

        for i in range(4):
            angle = self.rotation + (i * 90)
            rad = pygame.math.Vector2(1, 0).rotate(angle)
            start = (self.x + self.radius + rad.x * (self.radius - 15),
                    self.y + self.radius + rad.y * (self.radius - 15))
            end = (self.x + self.radius + rad.x * (self.radius + 5),
                  self.y + self.radius + rad.y * (self.radius + 5))
            pygame.draw.circle(screen, self.color, (int(start[0]), int(start[1])), 4)
            pygame.draw.circle(screen, (255, 255, 255), (int(end[0]), int(end[1])), 3)

        pygame.draw.circle(screen, (50, 50, 80),
                          (self.x + self.radius, self.y + self.radius),
                          self.radius - 15)

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x + 10, self.y + 10, self.width - 20, self.height - 20)


class MovingBlock(Obstacle):
    """移动方块（上下移动）"""

    def __init__(self, speed: float):
        size = random.randint(35, 50)
        x = SCREEN_WIDTH
        y = random.randint(100, SCREEN_HEIGHT - 100 - size)
        super().__init__(x, y, size, size, NEON_BLUE, speed)
        self.move_direction = 1
        self.move_speed = random.uniform(2, 4)
        self.base_y = y
        self.move_range = random.randint(80, 150)

    def update(self, dt: int):
        super().update(dt)
        self.y += self.move_direction * self.move_speed
        if abs(self.y - self.base_y) > self.move_range:
            self.move_direction *= -1

    def render(self, screen):
        glow = pygame.Surface((self.width + 15, self.height + 15), pygame.SRCALPHA)
        pygame.draw.rect(glow, (*self.color, 60),
                        (0, 0, self.width + 10, self.height + 10), border_radius=8)
        screen.blit(glow, (self.x - 7, self.y - 7))

        pygame.draw.rect(screen, self.color,
                        (self.x, self.y, self.width, self.height), border_radius=5)

        pygame.draw.line(screen, NEON_PINK,
                        (self.x + 8, self.y + self.height // 2),
                        (self.x + self.width - 8, self.y + self.height // 2), 3)

        pygame.draw.circle(screen, (255, 255, 255),
                          (self.x + self.width // 2, self.y + self.height // 2), 5)
