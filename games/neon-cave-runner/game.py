import pygame
import random
import json
import os
import sys

games_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, games_dir)

from core.event_system import EventBus, GameEvents
from components.player import Player
from components.obstacle import Trap, RotatingRing, MovingBlock
from components.collectible import Crystal, Rune
from components.powerup import PowerUp, ShieldPowerUp, LightningPowerUp, MagnetPowerUp
from components.particle import ParticleSystem
from systems.combo_system import ComboSystem
from systems.score_system import ScoreSystem
from systems.effect_system import EffectSystem
from systems.difficulty_system import DifficultySystem
from ui.hud import HUD, StartScreen, GameOverScreen

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

NEON_YELLOW = (255, 255, 0)
NEON_PINK = (255, 0, 255)
NEON_CYAN = (0, 255, 255)


class NeonCaveRunner:
    """霓虹洞穴探险主游戏类 - 集成新架构"""

    def __init__(self, screen):
        self.screen = screen
        self.state = "start"
        self.game_over_state = False

        self.event_bus = EventBus()
        self.score_system = ScoreSystem()
        self.combo_system = ComboSystem()
        self.effect_system = EffectSystem()
        self.difficulty_system = DifficultySystem()
        self.particle_system = ParticleSystem()

        self.player = None
        self.obstacles = []
        self.collectibles = []
        self.powerups = []

        self.last_obstacle_spawn = 0
        self.last_collectible_spawn = 0
        self.last_powerup_spawn = 0
        self.powerup_spawn_interval = 8000
        self.powerup_chance = 0.3

        self.start_screen = StartScreen()
        self.game_over_screen = GameOverScreen()
        self.hud = HUD()

        self.load_high_score()
        self.subscribe_events()

    def subscribe_events(self):
        """订阅游戏事件"""
        self.event_bus.subscribe(GameEvents.ITEM_COLLECTED, self.on_item_collected)
        self.event_bus.subscribe(GameEvents.PLAYER_HIT, self.on_player_hit)

    def load_high_score(self):
        """加载最高分"""
        save_path = os.path.join(os.path.dirname(__file__), 'save.json')
        try:
            with open(save_path, 'r') as f:
                data = json.load(f)
                self.score_system.high_score = data.get('high_score', 0)
        except FileNotFoundError:
            pass

    def save_high_score(self):
        """保存最高分"""
        save_path = os.path.join(os.path.dirname(__file__), 'save.json')
        with open(save_path, 'w') as f:
            json.dump({'high_score': self.score_system.get_high_score()}, f)

    def reset(self):
        """重置游戏状态"""
        self.player = Player()
        self.obstacles = []
        self.collectibles = []
        self.powerups = []
        self.particle_system.clear()
        self.effect_system = EffectSystem()
        self.difficulty_system.reset()
        self.combo_system.reset()
        self.score_system.reset()
        self.last_obstacle_spawn = pygame.time.get_ticks()
        self.last_collectible_spawn = pygame.time.get_ticks()
        self.last_powerup_spawn = pygame.time.get_ticks()
        self.game_over_state = False

    def spawn_obstacle(self, current_time):
        """生成障碍物"""
        interval = self.difficulty_system.get_spawn_interval()
        if current_time - self.last_obstacle_spawn > interval:
            obstacle_type = random.choice([Trap, Trap, RotatingRing, MovingBlock])
            self.obstacles.append(obstacle_type(self.difficulty_system.get_speed()))
            self.last_obstacle_spawn = current_time

    def spawn_collectible(self, current_time):
        """生成收集品"""
        interval = 1800 - int(self.difficulty_system.game_time / 100)
        if current_time - self.last_collectible_spawn > max(1000, interval):
            collectible_type = random.choice([Crystal, Rune])
            self.collectibles.append(collectible_type(self.difficulty_system.get_speed()))
            self.last_collectible_spawn = current_time

    def spawn_powerup(self, current_time):
        """生成道具"""
        if current_time - self.last_powerup_spawn > self.powerup_spawn_interval:
            if random.random() < self.powerup_chance:
                powerup_class = random.choice([ShieldPowerUp, LightningPowerUp, MagnetPowerUp])
                y = random.randint(50, SCREEN_HEIGHT - 80)
                self.powerups.append(powerup_class(SCREEN_WIDTH, y))
                self.last_powerup_spawn = current_time

    def on_item_collected(self, data):
        """处理物品收集事件"""
        self.combo_system.register_hit()
        multiplier = self.combo_system.get_multiplier()
        score = 50 * multiplier
        self.score_system.add_collectible_score(50, multiplier)

        x = data['x']
        y = data['y']
        color = data.get('color', NEON_YELLOW)

        self.effect_system.spawn_score_popup(x, y, score, multiplier > 1)

        self.particle_system.emit(x, y, color, 8)

        self.check_combo_tier()

    def check_combo_tier(self):
        """检查连击等级"""
        combo = self.combo_system.current_combo
        if combo == 10:
            self.effect_system.spawn_combo_popup(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3, 10, 2)
            self.effect_system.trigger_screen_flash(NEON_PINK, 100)
        elif combo == 25:
            self.effect_system.spawn_combo_popup(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3, 25, 3)
            self.effect_system.trigger_screen_flash(NEON_PINK, 150)
        elif combo == 50:
            self.effect_system.spawn_combo_popup(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3, 50, 5)
            self.effect_system.trigger_screen_flash(NEON_CYAN, 200)

    def on_player_hit(self, data):
        """处理玩家受伤事件"""
        if self.game_over_state:
            return

        if self.player.take_damage():
            self.game_over_state = True
            self.effect_system.trigger_slow_motion(500, 0.3)
            self.effect_system.trigger_screen_flash((255, 0, 0), 200)
            self.effect_system.trigger_screen_shake(15, 300)

            x = self.player.x + self.player.width // 2
            y = self.player.y + self.player.height // 2
            self.particle_system.emit(x, y, NEON_PINK, 30)

            self.score_system.update_high_score()
            self.save_high_score()

    def check_collisions(self):
        """检查碰撞"""
        if self.game_over_state:
            return

        player_rect = self.player.get_rect()

        for obstacle in self.obstacles[:]:
            if player_rect.colliderect(obstacle.get_rect()):
                self.event_bus.publish(GameEvents.PLAYER_HIT, obstacle)
                return

        for collectible in self.collectibles[:]:
            if player_rect.colliderect(collectible.get_rect()):
                x = collectible.x + collectible.size // 2
                y = collectible.y + collectible.size // 2
                self.event_bus.publish(GameEvents.ITEM_COLLECTED, {
                    'x': x,
                    'y': y,
                    'color': collectible.color
                })
                self.collectibles.remove(collectible)

        for powerup in self.powerups[:]:
            if player_rect.colliderect(powerup.get_rect()):
                powerup.apply(self.player, self)
                self.powerups.remove(powerup)
                self.particle_system.emit(
                    powerup.x + powerup.size // 2,
                    powerup.y + powerup.size // 2,
                    powerup.color,
                    12
                )

    def update_magnet_attraction(self):
        """更新磁铁吸引效果"""
        if self.player.magnet_active:
            player_center_x = self.player.x + self.player.width // 2
            player_center_y = self.player.y + self.player.height // 2

            for collectible in self.collectibles:
                dx = player_center_x - (collectible.x + collectible.size // 2)
                dy = player_center_y - (collectible.y + collectible.size // 2)
                dist = (dx ** 2 + dy ** 2) ** 0.5

                if dist < self.player.magnet_range and dist > 0:
                    collectible.x += dx * 0.08
                    collectible.y += dy * 0.08

    def update(self, keys, current_time, dt):
        """更新游戏状态"""
        if self.state != "running":
            return

        self.difficulty_system.update(dt)

        scaled_dt = int(dt * self.effect_system.get_time_scale())

        self.player.update(scaled_dt, keys)
        self.combo_system.update(scaled_dt)
        self.effect_system.update(scaled_dt)
        self.particle_system.update(scaled_dt)

        self.update_magnet_attraction()

        self.spawn_obstacle(current_time)
        self.spawn_collectible(current_time)
        self.spawn_powerup(current_time)

        for obstacle in self.obstacles[:]:
            obstacle.update(scaled_dt)
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)

        for collectible in self.collectibles[:]:
            collectible.update(scaled_dt)
            if collectible.is_off_screen():
                self.collectibles.remove(collectible)

        for powerup in self.powerups[:]:
            powerup.update(scaled_dt)
            if powerup.x + powerup.size < 0:
                self.powerups.remove(powerup)

        self.check_collisions()

        if self.game_over_state:
            if not self.effect_system.slow_motion.active:
                self.state = "gameover"

    def draw_background(self):
        """绘制背景"""
        self.screen.fill((10, 10, 30))

        for i in range(20):
            x = (i * 100 + self.difficulty_system.game_time * 0.3) % (SCREEN_WIDTH + 100) - 50
            y = 50 + (i % 5) * 120
            glow = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(glow, (30, 30, 60, 30), (30, 30), 30)
            self.screen.blit(glow, (x, y))

    def draw(self):
        """绘制游戏画面"""
        if self.state == "start":
            self.start_screen.render(self.screen)
            return

        shake_x, shake_y = self.effect_system.get_shake_offset()
        original_viewport = self.screen.get_clip()

        if shake_x != 0 or shake_y != 0:
            self.screen.set_clip(pygame.Rect(-shake_x, -shake_y, SCREEN_WIDTH, SCREEN_HEIGHT))

        self.draw_background()

        for obstacle in self.obstacles:
            obstacle.render(self.screen)

        for collectible in self.collectibles:
            collectible.render(self.screen)

        for powerup in self.powerups:
            powerup.render(self.screen)

        self.player.render(self.screen)

        self.particle_system.render(self.screen)

        self.effect_system.render(self.screen)

        self.hud.render(
            self.screen,
            score=self.score_system.get_score(),
            combo=self.combo_system.current_combo,
            multiplier=self.combo_system.get_multiplier(),
            has_shield=self.player.has_shield,
            magnet_active=self.player.magnet_active,
            dash_cooldown=self.player.dash_cooldown,
            is_dashing=self.player.is_dashing
        )

        if shake_x != 0 or shake_y != 0:
            self.screen.set_clip(original_viewport)

        if self.state == "gameover":
            self.game_over_screen.render(
                self.screen,
                score=self.score_system.get_score(),
                high_score=self.score_system.get_high_score()
            )

    def handle_input(self, event):
        """处理输入"""
        if event.type == pygame.KEYDOWN:
            if self.state == "start":
                if event.key == pygame.K_SPACE:
                    self.reset()
                    self.state = "running"
            elif self.state == "running":
                pass
            elif self.state == "gameover":
                if event.key == pygame.K_SPACE:
                    self.reset()
                    self.state = "running"
                elif event.key == pygame.K_ESCAPE:
                    self.state = "start"
