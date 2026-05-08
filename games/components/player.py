import pygame
import random
from .entity import MovingEntity

PLAYER_SIZE = 40
PLAYER_SPEED = 8
PLAYER_X_POSITION = 100
SCREEN_HEIGHT = 600

NEON_CYAN = (0, 255, 255)
NEON_PINK = (255, 0, 255)


class Player(MovingEntity):
    """玩家实体，支持技能和效果"""

    def __init__(self, x: float = PLAYER_X_POSITION, y: float = SCREEN_HEIGHT // 2):
        super().__init__(x, y, PLAYER_SPEED)
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        self.speed = PLAYER_SPEED

        self.velocity_y = 0
        self.acceleration = 0.8
        self.friction = 0.9

        self.has_shield = False
        self.magnet_active = False
        self.magnet_timer = 0
        self.magnet_range = 100

        self.is_invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 1500

        self.color_index = 0
        self.colors = [NEON_CYAN, NEON_PINK]
        self.trail_positions = []

        self.is_dashing = False
        self.dash_cooldown = 0
        self.dash_duration = 150
        self.dash_speed = 15
        self.DASH_COOLDOWN_MAX = 2000

    def update(self, dt: int, keys):
        if self.is_dashing:
            self.dash_duration -= dt
            self.is_invincible = True
            if self.dash_duration <= 0:
                self.is_dashing = False
                self.dash_duration = 150
                self.dash_cooldown = self.DASH_COOLDOWN_MAX
                self.is_invincible = False
        else:
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.velocity_y -= self.acceleration
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.velocity_y += self.acceleration

            if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                self.try_dash()

            self.velocity_y *= self.friction
            self.velocity_y = max(-self.speed, min(self.speed, self.velocity_y))

        self.y += self.velocity_y

        self.y = max(0, min(SCREEN_HEIGHT - self.height, self.y))

        self.color_index = (self.color_index + 1) % len(self.colors)

        trail_pos = (self.x + self.width // 2, self.y + self.height // 2)
        self.trail_positions.append(trail_pos)
        if len(self.trail_positions) > (20 if self.is_dashing else 10):
            self.trail_positions.pop(0)

        if self.magnet_active:
            self.magnet_timer -= dt
            if self.magnet_timer <= 0:
                self.magnet_active = False

        if self.is_invincible and not self.is_dashing:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.is_invincible = False

        if self.dash_cooldown > 0:
            self.dash_cooldown -= dt

    def try_dash(self):
        """尝试冲刺"""
        if self.dash_cooldown <= 0 and not self.is_dashing:
            self.is_dashing = True
            self.is_invincible = True
            self.trail_positions.clear()

    def activate_invincible(self, duration: int = None):
        """激活无敌状态"""
        self.is_invincible = True
        self.invincible_timer = duration or self.invincible_duration

    def take_damage(self) -> bool:
        """受到伤害，返回是否真的受伤"""
        if self.is_invincible:
            return False

        if self.has_shield:
            self.has_shield = False
            self.activate_invincible(1000)
            return False

        return True

    def render(self, screen):
        for i, pos in enumerate(self.trail_positions):
            alpha = int(150 * (i / len(self.trail_positions)))
            color = self.colors[(i // 2) % len(self.colors)]
            size = 8 if self.is_dashing else 5
            glow = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*color, alpha), (size, size), size)
            screen.blit(glow, (pos[0] - size, pos[1] - size))

        if not self.is_dashing and self.is_invincible and pygame.time.get_ticks() // 100 % 2:
            return

        color = self.colors[self.color_index]

        glow_surface = pygame.Surface((self.width + 20, self.height + 20), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (*color, 50),
                          (glow_surface.get_width() // 2, glow_surface.get_height() // 2),
                          self.width // 2 + 5)
        screen.blit(glow_surface, (self.x - 10, self.y - 10))

        pygame.draw.circle(screen, color,
                          (self.x + self.width // 2, self.y + self.height // 2),
                          self.width // 2)

        pygame.draw.circle(screen, (255, 255, 255),
                          (self.x + self.width // 2, self.y + self.height // 2),
                          self.width // 4)

        if self.has_shield:
            pygame.draw.circle(screen, (0, 255, 0, 128),
                              (self.x + self.width // 2, self.y + self.height // 2),
                              self.width // 2 + 10, 3)

        if self.magnet_active:
            magnet_glow = pygame.Surface((self.magnet_range * 2, self.magnet_range * 2), pygame.SRCALPHA)
            pygame.draw.circle(magnet_glow, (*NEON_PINK, 30),
                              (self.magnet_range, self.magnet_range), self.magnet_range, 2)
            screen.blit(magnet_glow, (self.x + self.width // 2 - self.magnet_range,
                                     self.y + self.height // 2 - self.magnet_range))
