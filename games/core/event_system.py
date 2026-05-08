from typing import Callable, Dict, List, Any

class EventBus:
    """事件总线，组件间通信"""

    def __init__(self):
        self._listeners: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, callback: Callable):
        """订阅事件"""
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        if callback not in self._listeners[event_type]:
            self._listeners[event_type].append(callback)

    def unsubscribe(self, event_type: str, callback: Callable):
        """取消订阅"""
        if event_type in self._listeners:
            if callback in self._listeners[event_type]:
                self._listeners[event_type].remove(callback)

    def publish(self, event_type: str, data: Any = None):
        """发布事件"""
        if event_type in self._listeners:
            for callback in self._listeners[event_type]:
                callback(data)

    def clear(self):
        """清除所有订阅"""
        self._listeners.clear()


class GameEvents:
    """预定义游戏事件类型"""

    PLAYER_MOVE = "player_move"
    ITEM_COLLECTED = "item_collected"
    PLAYER_HIT = "player_hit"
    PLAYER_DEATH = "player_death"
    SCORE_CHANGED = "score_changed"
    COMBO_UPDATED = "combo_updated"
    COMBO_BROKEN = "combo_broken"
    POWERUP_ACTIVATED = "powerup_activated"
    POWERUP_DEACTIVATED = "powerup_deactivated"
    SKILL_ACTIVATED = "skill_activated"
    SKILL_COOLDOWN = "skill_cooldown"
    GAME_START = "game_start"
    GAME_PAUSE = "game_pause"
    GAME_RESUME = "game_resume"
    GAME_OVER = "game_over"
    SCREEN_SHAKE = "screen_shake"
    SCREEN_FLASH = "screen_flash"
    LEVEL_COMPLETE = "level_complete"
    MILESTONE_REACHED = "milestone_reached"
