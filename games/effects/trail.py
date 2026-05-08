import pygame
from typing import List

class TrailEffect:
    """拖尾效果"""

    def __init__(self, max_length: int = 10, color_change: bool = True):
        self.positions: List[tuple] = []
        self.max_length = max_length
        self.color_change = color_change

    def update(self, x: float, y: float):
        """更新位置"""
        self.positions.append((x, y))
        if len(self.positions) > self.max_length:
            self.positions.pop(0)

    def render(self, screen, base_color: tuple = (0, 255, 255)):
        """渲染拖尾"""
        if len(self.positions) < 2:
            return

        for i, pos in enumerate(self.positions[:-1]):
            alpha = int(150 * (i / len(self.positions)))
            size = max(3, int(8 * (i / len(self.positions))))

            if self.color_change:
                color = base_color
            else:
                color = base_color

            glow = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*color, alpha), (size, size), size)
            screen.blit(glow, (pos[0] - size, pos[1] - size))

    def clear(self):
        """清空拖尾"""
        self.positions.clear()
