import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

NEON_YELLOW = (255, 255, 0)
NEON_PINK = (255, 0, 255)
NEON_CYAN = (0, 255, 255)
WHITE = (255, 255, 255)
GRAY = (150, 150, 150)


class HUD:
    """游戏抬头显示"""

    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.font_large = pygame.font.Font(None, 48)

    def render(self, screen, score: int, combo: int, multiplier: int,
               has_shield: bool = False, magnet_active: bool = False,
               dash_cooldown: float = 0, is_dashing: bool = False):
        """渲染HUD"""

        score_text = self.font.render(f"分数: {score}", True, NEON_YELLOW)
        screen.blit(score_text, (20, 20))

        if multiplier > 1:
            mult_text = self.font_large.render(f"×{multiplier}", True, NEON_PINK)
            screen.blit(mult_text, (20, 55))

        if combo >= 10:
            combo_color = NEON_CYAN
            combo_text = self.font.render(f"连击: {combo}", True, combo_color)
            screen.blit(combo_text, (20, 95))

        if has_shield:
            shield_text = self.font.render("🛡️ 护盾", True, (0, 255, 100))
            screen.blit(shield_text, (SCREEN_WIDTH - 120, 20))

        if magnet_active:
            magnet_text = self.font.render("🧲 磁铁", True, NEON_PURPLE)
            screen.blit(magnet_text, (SCREEN_WIDTH - 120, 50))

        if is_dashing:
            dash_text = self.font.render("⚡ 冲刺!", True, (255, 255, 0))
            screen.blit(dash_text, (SCREEN_WIDTH - 120, 80))
        elif dash_cooldown > 0:
            cooldown_percent = max(0, 1 - dash_cooldown / 2000)
            dash_bar_width = 80
            dash_bar_height = 8
            dash_bar_x = SCREEN_WIDTH - 120
            dash_bar_y = 85

            bg_surface = pygame.Surface((dash_bar_width, dash_bar_height))
            bg_surface.fill((50, 50, 50))
            screen.blit(bg_surface, (dash_bar_x, dash_bar_y))

            fg_surface = pygame.Surface((dash_bar_width * cooldown_percent, dash_bar_height))
            fg_surface.fill((0, 255, 255))
            screen.blit(fg_surface, (dash_bar_x, dash_bar_y))


class StartScreen:
    """开始界面"""

    def __init__(self):
        pygame.font.init()
        self.title_font = pygame.font.Font(None, 72)
        self.font = pygame.font.Font(None, 36)

    def render(self, screen):
        """渲染开始界面"""

        screen.fill((10, 10, 30))

        for i in range(20):
            x = (i * 100) % SCREEN_WIDTH
            y = 50 + (i % 5) * 120
            glow = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(glow, (30, 30, 60, 30), (30, 30), 30)
            screen.blit(glow, (x, y))

        title = self.title_font.render("霓虹洞穴探险", True, NEON_CYAN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))

        glow_title = self.title_font.render("霓虹洞穴探险", True, NEON_PINK)
        glow_rect = glow_title.get_rect(center=(SCREEN_WIDTH // 2 + 3, SCREEN_HEIGHT // 3 + 3))
        screen.blit(glow_title, glow_rect)
        screen.blit(title, title_rect)

        subtitle = self.font.render("NEON CAVE RUNNER", True, (128, 0, 128))
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 50))
        screen.blit(subtitle, subtitle_rect)

        instructions = self.font.render("按 空格键 开始游戏", True, WHITE)
        instructions_rect = instructions.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        screen.blit(instructions, instructions_rect)

        controls = self.font.render("使用 上/下 或 W/S 移动", True, GRAY)
        controls_rect = controls.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        screen.blit(controls, controls_rect)

        tips = self.font.render("收集水晶和符文获得更高分数!", True, NEON_YELLOW)
        tips_rect = tips.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150))
        screen.blit(tips, tips_rect)


class GameScreen:
    """游戏界面"""

    def __init__(self):
        self.font = pygame.font.Font(None, 36)

    def render_background(self, screen, game_time: int):
        """渲染游戏背景"""
        screen.fill((10, 10, 30))

        for i in range(20):
            x = (i * 100 + game_time * 0.5) % (SCREEN_WIDTH + 100) - 50
            y = 50 + (i % 5) * 120
            glow = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(glow, (30, 30, 60, 30), (30, 30), 30)
            screen.blit(glow, (x, y))


class GameOverScreen:
    """游戏结束界面"""

    def __init__(self):
        self.title_font = pygame.font.Font(None, 72)
        self.font = pygame.font.Font(None, 36)

    def render(self, screen, score: int, high_score: int):
        """渲染游戏结束界面"""

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        gameover = self.title_font.render("游戏结束", True, NEON_PINK)
        gameover_rect = gameover.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(gameover, gameover_rect)

        final_score = self.font.render(f"最终得分: {score}", True, NEON_YELLOW)
        final_score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(final_score, final_score_rect)

        if score >= high_score and score > 0:
            new_record = self.font.render("🏆 新纪录!", True, (255, 200, 0))
            new_record_rect = new_record.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            screen.blit(new_record, new_record_rect)

        high_score_text = self.font.render(f"最高分: {high_score}", True, GRAY)
        high_score_rect = high_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(high_score_text, high_score_rect)

        restart = self.font.render("按 空格键 重新开始", True, WHITE)
        restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 130))
        screen.blit(restart, restart_rect)

        menu = self.font.render("按 ESC 返回主菜单", True, GRAY)
        menu_rect = menu.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 170))
        screen.blit(menu, menu_rect)
