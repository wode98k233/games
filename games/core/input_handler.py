import pygame
from typing import Dict

class InputHandler:
    """输入处理系统"""

    def __init__(self):
        self.keys_pressed = {}
        self.keys_just_pressed = {}
        self.keys_just_released = {}
        self._previous_keys = {}

    def update(self):
        """更新按键状态"""
        self.keys_pressed = pygame.key.get_pressed()

        for key in range(len(self.keys_pressed)):
            is_pressed = self.keys_pressed[key] == 1
            was_pressed = self._previous_keys.get(key, 0) == 1

            self.keys_just_pressed[key] = is_pressed and not was_pressed
            self.keys_just_released[key] = not is_pressed and was_pressed

        self._previous_keys = self.keys_pressed.copy()

    def is_pressed(self, key) -> bool:
        """按键是否按住"""
        return self.keys_pressed.get(key, False)

    def is_just_pressed(self, key) -> bool:
        """按键是否刚刚按下"""
        return self.keys_just_pressed.get(key, False)

    def is_just_released(self, key) -> bool:
        """按键是否刚刚释放"""
        return self.keys_just_released.get(key, False)

    def clear(self):
        """清空状态"""
        self.keys_just_pressed.clear()
        self.keys_just_released.clear()


class KeyBindings:
    """按键绑定"""

    DEFAULT_BINDINGS = {
        'up': pygame.K_UP,
        'down': pygame.K_DOWN,
        'left': pygame.K_LEFT,
        'right': pygame.K_RIGHT,
        'jump': pygame.K_SPACE,
        'attack': pygame.K_z,
        'skill1': pygame.K_1,
        'skill2': pygame.K_2,
        'pause': pygame.K_ESCAPE,
    }

    def __init__(self, custom_bindings: Dict[str, int] = None):
        self.bindings = self.DEFAULT_BINDINGS.copy()
        if custom_bindings:
            self.bindings.update(custom_bindings)

    def get_key(self, action: str) -> int:
        """获取动作对应的按键"""
        return self.bindings.get(action, 0)

    def is_action_pressed(self, action: str, keys: pygame.key) -> bool:
        """检查动作是否按下"""
        key = self.get_key(action)
        return keys[key] if key else False
