class DifficultySystem:
    """难度系统"""

    def __init__(self):
        self.base_speed = 5
        self.current_speed = 5
        self.speed_increment = 0.001
        self.max_speed = 15

        self.base_spawn_interval = 1500
        self.current_spawn_interval = 1500
        self.min_spawn_interval = 800

        self.game_time = 0

    def update(self, dt: int):
        """更新难度"""
        self.game_time += dt

        self.current_speed = min(
            self.max_speed,
            self.base_speed + self.game_time * self.speed_increment
        )

        progress = min(1.0, self.game_time / 120000)
        self.current_spawn_interval = int(
            self.base_spawn_interval - (self.base_spawn_interval - self.min_spawn_interval) * progress
        )

    def get_speed(self) -> float:
        """获取当前速度"""
        return self.current_speed

    def get_spawn_interval(self) -> int:
        """获取生成间隔"""
        return self.current_spawn_interval

    def get_difficulty_level(self) -> int:
        """获取难度等级"""
        if self.current_speed < 7:
            return 1
        elif self.current_speed < 10:
            return 2
        elif self.current_speed < 13:
            return 3
        else:
            return 4

    def reset(self):
        """重置难度"""
        self.current_speed = self.base_speed
        self.current_spawn_interval = self.base_spawn_interval
        self.game_time = 0
