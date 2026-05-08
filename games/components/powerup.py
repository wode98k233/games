import pygame
import random
from .entity import Entity

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

NEON_GREEN = (0, 255, 100)
NEON_YELLOW = (255, 255, 0)
NEON_PURPLE = (128, 0, 128)


class PowerUp(Entity):
    """道具基类"""

    def __init__(self, x: float, y: float, powerup_type: str, color: tuple, size: int = 30):
        super().__init__(x, y)
        self.powerup_type = powerup_type
        self.color = color
        self.size = size
        self.width = size
        self.height = size
        self.speed = 0
        self.rotation = 0

    def update(self, dt: int):
        self.rotation += 3

    def apply(self, player, game):
        """应用效果到玩家 - 子类实现"""
        raise NotImplementedError


class ShieldPowerUp(PowerUp):
    """护盾道具 - 抵挡一次伤害"""

    def __init__(self, x: float, y: float):
        super().__init__(x, y, "shield", NEON_GREEN)

    def apply(self, player, game):
        player.has_shield = True


class LightningPowerUp(PowerUp):
    """闪电道具 - 清除所有障碍"""

    def __init__(self, x: float, y: float):
        super().__init__(x, y, "lightning", NEON_YELLOW)

    def apply(self, player, game):
        game.obstacles.clear()
        game.effect_system.trigger_screen_flash((255, 255, 255), 100)


class MagnetPowerUp(PowerUp):
    """磁铁道具 - 自动吸引附近水晶"""

    def __init__(self, x: float, y: float):
        super().__init__(x, y, "magnet", NEON_PURPLE)
        self.duration = 5000

    def apply(self, player, game):
        player.magnet_active = True
        player.magnet_timer = self.duration


class PowerUpFactory:
    """道具工厂"""

    @staticmethod
    def create_random(x: float, speed: float) -> PowerUp:
        """随机创建道具"""
        types = [ShieldPowerUp, LightningPowerUp, MagnetPowerUp]
        powerup_class = random.choice(types)
        y = random.randint(50, SCREEN_HEIGHT - 80)
        return powerup_class(x, y)
