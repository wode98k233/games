class ScoreSystem:
    """计分系统"""

    def __init__(self):
        self.score = 0
        self.high_score = 0
        self.base_score_per_second = 10
        self.base_score_per_crystal = 50

    def add_time_score(self, dt: int):
        """添加时间得分"""
        self.score += (self.base_score_per_second * dt) // 1000

    def add_collectible_score(self, base_score: int, multiplier: int = 1):
        """添加收集品得分"""
        self.score += base_score * multiplier

    def add_bonus_score(self, bonus: int):
        """添加奖励得分"""
        self.score += bonus

    def update_high_score(self):
        """更新最高分"""
        if self.score > self.high_score:
            self.high_score = self.score

    def reset(self):
        """重置分数"""
        self.update_high_score()
        self.score = 0

    def get_score(self) -> int:
        """获取当前分数"""
        return self.score

    def get_high_score(self) -> int:
        """获取最高分"""
        return self.high_score
