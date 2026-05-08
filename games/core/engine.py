import pygame
from abc import ABC, abstractmethod

class GameEngine(ABC):
    """游戏引擎基类，封装通用游戏循环"""

    def __init__(self, screen_size=(800, 600), fps=60, title="Game"):
        pygame.init()
        self.screen = pygame.display.set_mode(screen_size)
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps
        self.running = False
        self.delta_time = 0
        self.game_time = 0

    def run(self):
        """主循环"""
        self.running = True
        self.on_start()

        while self.running:
            self.delta_time = self.clock.tick(self.fps)
            self.game_time += self.delta_time

            self.handle_events()
            self.update(self.delta_time)
            self.render()

            pygame.display.flip()

        self.on_exit()
        pygame.quit()

    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            self.on_event(event)

    @abstractmethod
    def update(self, dt):
        """更新逻辑 - 子类实现"""
        pass

    @abstractmethod
    def render(self):
        """渲染画面 - 子类实现"""
        pass

    def on_event(self, event):
        """事件处理 - 可重写"""
        pass

    def on_start(self):
        """游戏开始回调 - 可重写"""
        pass

    def on_exit(self):
        """游戏退出回调 - 可重写"""
        pass

    def stop(self):
        """停止游戏"""
        self.running = False
