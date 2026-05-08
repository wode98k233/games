import pygame

class FloatingNumber:
    """漂浮数字效果"""

    def __init__(self, x: float, y: float, text: str, color: tuple, font_size: int = 28):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.font = pygame.font.Font(None, font_size)
        self.velocity_y = -2
        self.life = 1000
        self.max_life = 1000
        self.alpha = 255

    def update(self, dt: int):
        """更新数字"""
        self.y += self.velocity_y
        self.life -= dt
        self.alpha = int(255 * max(0, self.life / self.max_life))

    def render(self, screen):
        """渲染数字"""
        if self.alpha > 0:
            text_surface = self.font.render(self.text, True, self.color)
            text_surface.set_alpha(self.alpha)
            rect = text_surface.get_rect(center=(self.x, self.y))
            screen.blit(text_surface, rect)

    def is_dead(self) -> bool:
        """是否消亡"""
        return self.life <= 0
