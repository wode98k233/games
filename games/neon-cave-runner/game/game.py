import pygame
import random
from .constants import *
from .player import Player
from .obstacle import Trap, RotatingRing, MovingBlock
from .collectible import Crystal, Rune

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.state = "start"
        self.player = None
        self.obstacles = []
        self.collectibles = []
        self.score = 0
        self.game_speed = OBSTACLE_BASE_SPEED
        self.last_obstacle_spawn = 0
        self.last_collectible_spawn = 0
        self.game_time = 0
        self.particles = []
        self.font = None
        self.title_font = None
        
    def init(self):
        pygame.font.init()
        self.font = pygame.font.Font(None, 36)
        self.title_font = pygame.font.Font(None, 72)
        
    def reset(self):
        self.player = Player()
        self.obstacles = []
        self.collectibles = []
        self.score = 0
        self.game_speed = OBSTACLE_BASE_SPEED
        self.last_obstacle_spawn = pygame.time.get_ticks()
        self.last_collectible_spawn = pygame.time.get_ticks()
        self.game_time = 0
        self.particles = []
        
    def spawn_obstacle(self, current_time):
        if current_time - self.last_obstacle_spawn > OBSTACLE_SPAWN_INTERVAL:
            obstacle_type = random.choice([Trap, Trap, RotatingRing, MovingBlock])
            self.obstacles.append(obstacle_type(self.game_speed))
            self.last_obstacle_spawn = current_time
            
    def spawn_collectible(self, current_time):
        if current_time - self.last_collectible_spawn > COLLECTIBLE_SPAWN_INTERVAL:
            collectible_type = random.choice([Crystal, Rune])
            self.collectibles.append(collectible_type(self.game_speed))
            self.last_collectible_spawn = current_time
            
    def spawn_particle(self, x, y, color):
        for _ in range(8):
            angle = random.uniform(0, 2 * 3.14159)
            speed = random.uniform(2, 5)
            self.particles.append({
                'x': x,
                'y': y,
                'vx': speed * pygame.math.Vector2(1, 0).rotate_rad(angle).x,
                'vy': speed * pygame.math.Vector2(1, 0).rotate_rad(angle).y,
                'life': 30,
                'color': color
            })
            
    def update_particles(self):
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['life'] -= 1
            if particle['life'] <= 0:
                self.particles.remove(particle)
                
    def draw_particles(self):
        for particle in self.particles:
            alpha = int(255 * particle['life'] / 30)
            glow = pygame.Surface((8, 8), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*particle['color'], alpha), (4, 4), 4)
            self.screen.blit(glow, (particle['x'] - 4, particle['y'] - 4))
            
    def check_collisions(self):
        player_rect = self.player.get_rect()
        
        for obstacle in self.obstacles:
            if player_rect.colliderect(obstacle.get_rect()):
                return True
        return False
    
    def check_collectibles(self):
        player_rect = self.player.get_rect()
        collected = 0
        
        for collectible in self.collectibles[:]:
            if player_rect.colliderect(collectible.get_rect()):
                self.spawn_particle(
                    collectible.x + collectible.size // 2,
                    collectible.y + collectible.size // 2,
                    collectible.color
                )
                self.collectibles.remove(collectible)
                self.score += SCORE_PER_CRYSTAL
                collected += 1
        return collected
    
    def update(self, keys, current_time):
        if self.state != "running":
            return
            
        self.player.update(keys)
        
        self.game_time += 1
        self.score += SCORE_PER_SECOND // FPS
        
        self.game_speed = OBSTACLE_BASE_SPEED + (self.game_time * SPEED_INCREMENT)
        
        self.spawn_obstacle(current_time)
        self.spawn_collectible(current_time)
        
        for obstacle in self.obstacles[:]:
            obstacle.update()
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)
                
        for collectible in self.collectibles[:]:
            collectible.update()
            if collectible.is_off_screen():
                self.collectibles.remove(collectible)
                
        self.check_collectibles()
        
        if self.check_collisions():
            self.state = "gameover"
            
        self.update_particles()
        
    def draw_background(self):
        self.screen.fill(DARK_BG)
        
        for i in range(20):
            x = (i * 100 + self.game_time * 0.5) % (SCREEN_WIDTH + 100) - 50
            y = 50 + (i % 5) * 120
            glow = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(glow, (30, 30, 60, 30), (30, 30), 30)
            self.screen.blit(glow, (x, y))
            
    def draw_start_screen(self):
        self.draw_background()
        
        title = self.title_font.render("霓虹洞穴探险", True, NEON_CYAN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        
        glow_title = self.title_font.render("霓虹洞穴探险", True, NEON_PINK)
        glow_rect = glow_title.get_rect(center=(SCREEN_WIDTH // 2 + 3, SCREEN_HEIGHT // 3 + 3))
        self.screen.blit(glow_title, glow_rect)
        self.screen.blit(title, title_rect)
        
        subtitle = self.font.render("NEON CAVE RUNNER", True, NEON_PURPLE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 50))
        self.screen.blit(subtitle, subtitle_rect)
        
        instructions = self.font.render("按 空格键 开始游戏", True, WHITE)
        instructions_rect = instructions.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(instructions, instructions_rect)
        
        controls = self.font.render("使用 上/下 或 W/S 移动", True, (150, 150, 150))
        controls_rect = controls.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(controls, controls_rect)
        
    def draw_game_screen(self):
        self.draw_background()
        
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
            
        for collectible in self.collectibles:
            collectible.draw(self.screen)
            
        self.player.draw(self.screen)
        
        self.draw_particles()
        
        score_text = self.font.render(f"分数: {self.score}", True, NEON_YELLOW)
        self.screen.blit(score_text, (20, 20))
        
        speed_text = self.font.render(f"速度: {self.game_speed:.1f}", True, (100, 100, 100))
        self.screen.blit(speed_text, (20, 60))
        
    def draw_gameover_screen(self):
        self.draw_background()
        
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        for collectible in self.collectibles:
            collectible.draw(self.screen)
        self.player.draw(self.screen)
        
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        gameover = self.title_font.render("游戏结束", True, NEON_PINK)
        gameover_rect = gameover.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(gameover, gameover_rect)
        
        final_score = self.font.render(f"最终得分: {self.score}", True, NEON_YELLOW)
        final_score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(final_score, final_score_rect)
        
        restart = self.font.render("按 空格键 重新开始", True, WHITE)
        restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(restart, restart_rect)
        
        menu = self.font.render("按 ESC 返回主菜单", True, (150, 150, 150))
        menu_rect = menu.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(menu, menu_rect)
        
    def draw(self):
        if self.state == "start":
            self.draw_start_screen()
        elif self.state == "running":
            self.draw_game_screen()
        elif self.state == "gameover":
            self.draw_gameover_screen()
            
    def handle_input(self, event):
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
