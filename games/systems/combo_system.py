class ComboSystem:
    """连击系统"""

    def __init__(self):
        self.current_combo = 0
        self.max_combo = 0
        self.combo_timer = 0
        self.combo_timeout = 2000
        self.multiplier_tiers = [
            (10, 2),
            (25, 3),
            (50, 5),
        ]
        self.last_combo_threshold = 0

    def register_hit(self):
        """记录一次收集"""
        self.current_combo += 1
        self.max_combo = max(self.max_combo, self.current_combo)
        self.combo_timer = self.combo_timeout

    def break_combo(self):
        """中断连击"""
        if self.current_combo > 0:
            self.current_combo = 0

    def update(self, dt: int):
        """更新连击计时"""
        if self.combo_timer > 0:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.break_combo()

    def get_multiplier(self) -> int:
        """获取当前倍率"""
        multiplier = 1
        for threshold, mult in self.multiplier_tiers:
            if self.current_combo >= threshold:
                multiplier = mult
        return multiplier

    def calculate_score(self, base_score: int) -> int:
        """计算带倍率的得分"""
        return base_score * self.get_multiplier()

    def get_combo_tier(self) -> tuple:
        """获取连击等级"""
        for threshold, mult in reversed(self.multiplier_tiers):
            if self.current_combo >= threshold:
                return (threshold, mult)
        return (0, 1)

    def reset(self):
        """重置连击"""
        self.current_combo = 0
        self.max_combo = 0
        self.combo_timer = 0
        self.last_combo_threshold = 0

    def just_reached_tier(self, threshold: int) -> bool:
        """是否刚刚达到某个等级"""
        if self.current_combo >= threshold and self.last_combo_threshold < threshold:
            self.last_combo_threshold = threshold
            return True
        return False
