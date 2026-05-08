import pygame
import random

class ScreenEffects:
    """屏幕效果管理器"""

    def __init__(self, screen_size):
        self.screen_size = screen_size
        self.shake_offset = (0, 0)
        self.flash_alpha = 0
        self.flash_color = (255, 255, 255)

    def apply_shake(self, intensity: int, duration_ms: int):
        """应用屏幕震动"""
        self.shake_offset = (
            random.randint(-intensity, intensity),
            random.randint(-intensity, intensity)
        )

    def clear_shake(self):
        """清除震动"""
        self.shake_offset = (0, 0)

    def apply_flash(self, color: tuple, alpha: int = 150):
        """应用屏幕闪光"""
        self.flash_color = color
        self.flash_alpha = alpha

    def render_flash(self, screen):
        """渲染闪光效果"""
        if self.flash_alpha > 0:
            flash_surface = pygame.Surface(self.screen_size, pygame.SRCALPHA)
            flash_surface.fill((*self.flash_color, self.flash_alpha))
            screen.blit(flash_surface, (0, 0))
            self.flash_alpha = max(0, self.flash_alpha - 10)

    def get_shake_offset(self) -> tuple:
        """获取震动偏移"""
        return self.shake_offset
