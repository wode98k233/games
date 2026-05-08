from abc import ABC, abstractmethod

class GameState(ABC):
    """游戏状态基类"""

    def __init__(self, state_machine):
        self.state_machine = state_machine

    def on_enter(self):
        """进入状态时调用"""
        pass

    def on_exit(self):
        """退出状态时调用"""
        pass

    @abstractmethod
    def update(self, dt):
        """更新逻辑"""
        pass

    @abstractmethod
    def render(self, screen):
        """渲染画面"""
        pass


class StateMachine:
    """游戏状态管理"""

    def __init__(self):
        self.states = {}
        self.current_state = None

    def add_state(self, name, state):
        """添加状态"""
        self.states[name] = state

    def change_state(self, name):
        """切换状态"""
        if self.current_state:
            self.current_state.on_exit()

        self.current_state = self.states.get(name)

        if self.current_state:
            self.current_state.on_enter()
            return True
        return False

    def update(self, dt):
        """更新当前状态"""
        if self.current_state:
            self.current_state.update(dt)

    def render(self, screen):
        """渲染当前状态"""
        if self.current_state:
            self.current_state.render(screen)

    @property
    def current_state_name(self):
        """获取当前状态名"""
        return self.current_state.__class__.__name__ if self.current_state else None
