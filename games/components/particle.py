import pygame
import random
from typing import List

class ParticleSystem:
    """粒子系统"""

    def __init__(self):
        self.particles: List[dict] = []

    def emit(self, x: float, y: float, color: tuple, count: int = 8):
        """发射粒子"""
        for _ in range(count):
            angle = random.uniform(0, 2 * 3.14159)
            speed = random.uniform(2, 5)
            self.particles.append({
                'x': x,
                'y': y,
                'vx': speed * pygame.math.Vector2(1, 0).rotate_rad(angle).x,
                'vy': speed * pygame.math.Vector2(1, 0).rotate_rad(angle).y,
                'life': 30,
                'max_life': 30,
                'color': color,
                'size': random.randint(3, 6)
            })

    def update(self, dt: int):
        """更新粒子"""
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vx'] *= 0.95
            particle['vy'] *= 0.95
            particle['life'] -= 1
            if particle['life'] <= 0:
                self.particles.remove(particle)

    def render(self, screen):
        """渲染粒子"""
        for particle in self.particles:
            alpha = int(255 * particle['life'] / particle['max_life'])
            size = int(particle['size'] * (particle['life'] / particle['max_life']))
            glow = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*particle['color'], alpha), (size, size), size)
            screen.blit(glow, (particle['x'] - size, particle['y'] - size))

    def clear(self):
        """清空粒子"""
        self.particles.clear()

    def __len__(self):
        return len(self.particles)
