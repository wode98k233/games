import pygame
from abc import ABC, abstractmethod

class Entity(ABC):
    """所有游戏实体的基类"""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.width = 0
        self.height = 0
        self.speed = 0
        self.active = True

    @abstractmethod
    def update(self, dt: int):
        """更新逻辑"""
        pass

    @abstractmethod
    def render(self, screen):
        """渲染画面"""
        pass

    def get_rect(self) -> pygame.Rect:
        """获取碰撞矩形"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def collides_with(self, other: 'Entity') -> bool:
        """碰撞检测"""
        return self.get_rect().colliderect(other.get_rect())

    def is_off_screen(self, screen_width: int) -> bool:
        """是否移出屏幕"""
        return self.x + self.width < 0

    def destroy(self):
        """销毁实体"""
        self.active = False


class MovingEntity(Entity):
    """移动实体基类"""

    def __init__(self, x: float, y: float, speed: float = 0):
        super().__init__(x, y)
        self.speed = speed
        self.velocity_x = 0
        self.velocity_y = 0

    def update(self, dt: int):
        self.x += self.velocity_x
        self.y += self.velocity_y
