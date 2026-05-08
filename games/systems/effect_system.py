import pygame
import random
from typing import List


class ScreenShake:
    """屏幕震动效果"""

    def __init__(self):
        self.active = False
        self.intensity = 0
        self.duration = 0
        self.offset_x = 0
        self.offset_y = 0

    def start(self, intensity: int, duration: int):
        """启动震动"""
        self.active = True
        self.intensity = intensity
        self.duration = duration

    def update(self, dt: int):
        """更新震动"""
        if self.active:
            self.duration -= dt
            if self.duration <= 0:
                self.active = False
                self.offset_x = 0
                self.offset_y = 0
            else:
                self.offset_x = random.randint(-self.intensity, self.intensity)
                self.offset_y = random.randint(-self.intensity, self.intensity)

    def get_offset(self) -> tuple:
        """获取震动偏移"""
        return (self.offset_x, self.offset_y) if self.active else (0, 0)


class ScreenFlash:
    """屏幕闪光效果"""

    def __init__(self):
        self.active = False
        self.color = (255, 255, 255)
        self.duration = 0
        self.remaining = 0

    def start(self, color: tuple, duration: int):
        """启动闪光"""
        self.active = True
        self.color = color
        self.duration = duration
        self.remaining = duration

    def update(self, dt: int):
        """更新闪光"""
        if self.active:
            self.remaining -= dt
            if self.remaining <= 0:
                self.active = False

    def render(self, screen):
        """渲染闪光"""
        if self.active:
            alpha = int(150 * (self.remaining / self.duration))
            flash_surface = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            flash_surface.fill((*self.color, alpha))
            screen.blit(flash_surface, (0, 0))


class NumberPopup:
    """数字弹出效果"""

    def __init__(self, x: float, y: float, text: str, color: tuple):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.velocity_y = -3
        self.life = 1000
        self.max_life = 1000
        self.scale = 1.5

    def update(self, dt: int):
        """更新弹出"""
        self.y += self.velocity_y
        self.life -= dt
        if self.life > self.max_life - 200:
            self.scale = 1.5 - 0.5 * ((self.max_life - self.life) / 200)

    def render(self, screen):
        """渲染弹出"""
        alpha = int(255 * (self.life / self.max_life))
        font = pygame.font.Font(None, int(28 * self.scale))
        text_surface = font.render(self.text, True, self.color)
        text_surface.set_alpha(alpha)
        rect = text_surface.get_rect(center=(self.x, self.y))
        screen.blit(text_surface, rect)

    def is_finished(self) -> bool:
        """是否完成"""
        return self.life <= 0


class SlowMotion:
    """慢动作效果"""

    def __init__(self):
        self.active = False
        self.duration = 0
        self.remaining = 0
        self.time_scale = 1.0

    def start(self, duration: int, time_scale: float = 0.3):
        """启动慢动作"""
        self.active = True
        self.duration = duration
        self.remaining = duration
        self.time_scale = time_scale

    def update(self, dt: int):
        """更新慢动作"""
        if self.active:
            self.remaining -= dt
            if self.remaining <= 0:
                self.active = False
                self.time_scale = 1.0

    def get_time_scale(self) -> float:
        """获取时间缩放"""
        return self.time_scale if self.active else 1.0


class EffectSystem:
    """效果系统"""

    def __init__(self):
        self.screen_shake = ScreenShake()
        self.screen_flash = ScreenFlash()
        self.slow_motion = SlowMotion()
        self.number_popups: List[NumberPopup] = []

    def update(self, dt: int):
        """更新所有效果"""
        self.screen_shake.update(dt)
        self.screen_flash.update(dt)
        self.slow_motion.update(dt)

        scaled_dt = int(dt * self.slow_motion.get_time_scale())
        for popup in self.number_popups[:]:
            popup.update(scaled_dt)
            if popup.is_finished():
                self.number_popups.remove(popup)

    def render(self, screen):
        """渲染所有效果"""
        self.screen_flash.render(screen)

        for popup in self.number_popups:
            popup.render(screen)

    def trigger_screen_shake(self, intensity: int, duration: int):
        """触发屏幕震动"""
        self.screen_shake.start(intensity, duration)

    def trigger_screen_flash(self, color: tuple, duration: int):
        """触发屏幕闪光"""
        self.screen_flash.start(color, duration)

    def trigger_slow_motion(self, duration: int, time_scale: float = 0.3):
        """触发慢动作"""
        self.slow_motion.start(duration, time_scale)

    def spawn_score_popup(self, x: float, y: float, score: int, is_combo: bool = False):
        """生成得分弹出"""
        color = (255, 255, 0) if not is_combo else (255, 0, 255)
        self.number_popups.append(
            NumberPopup(x, y, f"+{score}", color)
        )

    def spawn_combo_popup(self, x: float, y: float, combo: int, multiplier: int):
        """生成连击弹出"""
        text = f"{combo} COMBO! ×{multiplier}"
        color = (255, 0, 255)
        popup = NumberPopup(x, y, text, color)
        popup.velocity_y = -2
        popup.life = 1500
        popup.max_life = 1500
        self.number_popups.append(popup)

    def get_shake_offset(self) -> tuple:
        """获取震动偏移"""
        return self.screen_shake.get_offset()

    def get_time_scale(self) -> float:
        """获取时间缩放"""
        return self.slow_motion.get_time_scale()
