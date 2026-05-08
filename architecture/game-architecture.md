# 霓虹洞穴探险 - 游戏架构设计文档

## 一、架构目标

构建一个**模块化、可扩展、高复用性**的游戏框架，支持：
1. 当前"霓虹洞穴探险"游戏的完整功能升级
2. 未来多个不同类型的游戏扩展
3. 游戏组件的高度复用

## 二、核心架构设计

### 2.1 整体架构分层

```
┌─────────────────────────────────────────────────────────┐
│                    Presentation Layer                   │
│  (UI渲染、动画、特效、粒子系统)                          │
├─────────────────────────────────────────────────────────┤
│                    Game Logic Layer                    │
│  (游戏规则、碰撞检测、计分系统、技能系统)                 │
├─────────────────────────────────────────────────────────┤
│                    Entity Layer                         │
│  (玩家、障碍物、道具、收集品)                            │
├─────────────────────────────────────────────────────────┤
│                    Core Layer                          │
│  (游戏引擎、事件系统、输入处理、状态机)                   │
└─────────────────────────────────────────────────────────┘
```

### 2.2 核心模块划分

```
games/
├── core/                    # 核心框架（可复用）
│   ├── __init__.py
│   ├── engine.py            # 游戏引擎基类
│   ├── state_machine.py     # 状态机
│   ├── event_system.py      # 事件系统
│   ├── input_handler.py     # 输入处理
│   ├── collision.py         # 碰撞检测系统
│   └── audio_manager.py     # 音频管理（预留）
│
├── components/              # 游戏组件库
│   ├── __init__.py
│   ├── entity.py            # 实体基类
│   ├── player.py            # 玩家组件
│   ├── obstacle.py          # 障碍物组件
│   ├── collectible.py       # 收集品组件
│   ├── powerup.py           # 道具组件
│   └── particle.py          # 粒子系统
│
├── systems/                 # 游戏系统
│   ├── __init__.py
│   ├── score_system.py      # 计分系统
│   ├── combo_system.py      # 连击系统
│   ├── skill_system.py      # 技能系统
│   ├── difficulty_system.py # 难度系统
│   └── effect_system.py    # 效果系统（震屏、闪光等）
│
├── ui/                      # UI系统
│   ├── __init__.py
│   ├── screen.py            # 界面基类
│   ├── start_screen.py      # 开始界面
│   ├── game_screen.py       # 游戏界面
│   ├── gameover_screen.py  # 结束界面
│   └── hud.py               # 游戏抬头显示
│
├── effects/                 # 视觉效果
│   ├── __init__.py
│   ├── screen_effect.py     # 屏幕效果（震屏、闪屏）
│   ├── number_popup.py      # 数字弹出
│   └── trail.py             # 拖尾效果
│
└── neon-cave-runner/       # 当前游戏
    ├── main.py
    └── game.py              # 游戏主类
```

## 三、核心模块详细设计

### 3.1 Core Layer - 核心层

#### 3.1.1 游戏引擎 (Engine)

```python
class GameEngine:
    """游戏引擎基类，封装通用游戏循环"""

    def __init__(self, screen_size, fps=60):
        self.screen = None
        self.clock = Clock()
        self.fps = fps
        self.running = False
        self.state_machine = StateMachine()
        self.event_bus = EventBus()
        self.delta_time = 0

    def run(self):
        """主循环"""
        while self.running:
            dt = self.clock.tick(self.fps)
            self.update(dt)
            self.render()

    def update(self, dt):
        """更新逻辑"""
        raise NotImplementedError

    def render(self):
        """渲染画面"""
        raise NotImplementedError
```

#### 3.1.2 状态机 (StateMachine)

```python
class StateMachine:
    """游戏状态管理"""

    def __init__(self):
        self.states = {}
        self.current_state = None

    def add_state(self, name, state):
        self.states[name] = state

    def change_state(self, name):
        if self.current_state:
            self.current_state.on_exit()
        self.current_state = self.states.get(name)
        if self.current_state:
            self.current_state.on_enter()

    def update(self, dt):
        if self.current_state:
            self.current_state.update(dt)

    def render(self, screen):
        if self.current_state:
            self.current_state.render(screen)


class GameState:
    """游戏状态基类"""

    def on_enter(self): pass
    def on_exit(self): pass
    def update(self, dt): pass
    def render(self, screen): pass
```

#### 3.1.3 事件系统 (EventBus)

```python
class EventBus:
    """事件总线，组件间通信"""

    def __init__(self):
        self.listeners = {}

    def subscribe(self, event_type, callback):
        if event_type not in self.listeners:
            self.listeners[event_type] = []
        self.listeners[event_type].append(callback)

    def publish(self, event_type, data=None):
        if event_type in self.listeners:
            for callback in self.listeners[event_type]:
                callback(data)

# 预定义事件类型
class GameEvents:
    ITEM_COLLECTED = "item_collected"
    PLAYER_HIT = "player_hit"
    SCORE_CHANGED = "score_changed"
    COMBO_UPDATED = "combo_updated"
    POWERUP_ACTIVATED = "powerup_activated"
```

### 3.2 Components Layer - 组件层

#### 3.2.1 实体基类 (Entity)

```python
class Entity:
    """所有游戏实体的基类"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 0
        self.height = 0
        self.speed = 0
        self.active = True

    def update(self, dt): pass

    def render(self, screen): pass

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def collides_with(self, other):
        return self.get_rect().colliderect(other.get_rect())

    def is_off_screen(self, screen_width):
        return self.x + self.width < 0
```

#### 3.2.2 玩家组件 (Player)

```python
class Player(Entity):
    """玩家实体，支持扩展"""

    def __init__(self, x, y):
        super().__init__(x, y)
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.velocity_y = 0
        self.acceleration = 0.8  # 加速度
        self.friction = 0.9      # 摩擦力

        # 技能相关
        self.skill_cooldowns = {}
        self.is_invincible = False
        self.invincible_timer = 0

        # 效果
        self.trail = TrailEffect()

    def update(self, dt, keys):
        # 带惯性的移动
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.velocity_y -= self.acceleration
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.velocity_y += self.acceleration

        self.velocity_y *= self.friction
        self.velocity_y = max(-self.speed, min(self.speed, self.velocity_y))
        self.y += self.velocity_y

        # 边界检测
        self.y = max(0, min(SCREEN_HEIGHT - self.height, self.y))

        # 更新拖尾
        self.trail.update(self.x + self.width // 2, self.y + self.height // 2)

        # 无敌时间更新
        if self.is_invincible:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.is_invincible = False

    def activate_skill(self, skill_name):
        """激活技能"""
        if self.skill_cooldowns.get(skill_name, 0) <= 0:
            # 执行技能
            pass

    def take_damage(self):
        """受到伤害"""
        if not self.is_invincible:
            return True
        return False

    def render(self, screen):
        self.trail.render(screen)
        # 渲染玩家（带闪烁效果）
        if not self.is_invincible or int(pygame.time.get_ticks() / 100) % 2:
            # 渲染逻辑
            pass
```

#### 3.2.3 道具系统 (PowerUp)

```python
class PowerUp(Entity):
    """道具基类"""

    def __init__(self, x, y, powerup_type):
        super().__init__(x, y)
        self.powerup_type = powerup_type
        self.width = COLLECTIBLE_SIZE
        self.height = COLLECTIBLE_SIZE

    def apply(self, player, game):
        """应用效果到玩家"""
        raise NotImplementedError


class ShieldPowerUp(PowerUp):
    """护盾道具"""

    def __init__(self, x, y):
        super().__init__(x, y, "shield")
        self.color = NEON_GREEN

    def apply(self, player, game):
        player.has_shield = True
        game.event_bus.publish(GameEvents.POWERUP_ACTIVATED, "shield")


class LightningPowerUp(PowerUp):
    """闪电道具 - 清除所有障碍"""

    def __init__(self, x, y):
        super().__init__(x, y, "lightning")
        self.color = NEON_YELLOW

    def apply(self, player, game):
        game.obstacles.clear()
        game.effect_system.trigger_screen_flash(WHITE, 100)
        game.event_bus.publish(GameEvents.POWERUP_ACTIVATED, "lightning")


class MagnetPowerUp(PowerUp):
    """磁铁道具"""

    def __init__(self, x, y):
        super().__init__(x, y, "magnet")
        self.color = NEON_PURPLE
        self.duration = 5000

    def apply(self, player, game):
        player.magnet_active = True
        player.magnet_timer = self.duration
        game.event_bus.publish(GameEvents.POWERUP_ACTIVATED, "magnet")
```

### 3.3 Systems Layer - 系统层

#### 3.3.1 连击系统 (ComboSystem)

```python
class ComboSystem:
    """连击计分系统"""

    def __init__(self):
        self.current_combo = 0
        self.max_combo = 0
        self.combo_timer = 0
        self.combo_timeout = 2000  # 2秒无收集则重置
        self.multiplier_tiers = [
            (10, 2),   # 10连击 = 2倍
            (25, 3),   # 25连击 = 3倍
            (50, 5),   # 50连击 = 5倍
        ]

    def register_hit(self):
        """记录一次收集"""
        self.current_combo += 1
        self.max_combo = max(self.max_combo, self.current_combo)
        self.combo_timer = self.combo_timeout

    def get_multiplier(self):
        """获取当前倍率"""
        multiplier = 1
        for threshold, mult in self.multiplier_tiers:
            if self.current_combo >= threshold:
                multiplier = mult
        return multiplier

    def update(self, dt):
        if self.combo_timer > 0:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.current_combo = 0

    def calculate_score(self, base_score):
        """计算带倍率的得分"""
        return base_score * self.get_multiplier()
```

#### 3.3.2 效果系统 (EffectSystem)

```python
class EffectSystem:
    """屏幕效果系统"""

    def __init__(self):
        self.screen_shake = ScreenShake()
        self.screen_flash = ScreenFlash()
        self.number_popups = []

    def update(self, dt):
        self.screen_shake.update(dt)
        self.screen_flash.update(dt)
        for popup in self.number_popups[:]:
            popup.update(dt)
            if popup.is_finished():
                self.number_popups.remove(popup)

    def render(self, screen):
        self.screen_flash.render(screen)
        for popup in self.number_popups:
            popup.render(screen)

    def trigger_screen_shake(self, intensity, duration):
        """触发屏幕震动"""
        self.screen_shake.start(intensity, duration)

    def trigger_screen_flash(self, color, duration):
        """触发屏幕闪光"""
        self.screen_flash.start(color, duration)

    def spawn_score_popup(self, x, y, score, is_combo=False):
        """生成得分弹出"""
        color = NEON_YELLOW if not is_combo else NEON_PINK
        self.number_popups.append(
            NumberPopup(x, y, f"+{score}", color)
        )


class ScreenShake:
    """屏幕震动效果"""

    def __init__(self):
        self.active = False
        self.intensity = 0
        self.duration = 0
        self.offset_x = 0
        self.offset_y = 0

    def start(self, intensity, duration):
        self.active = True
        self.intensity = intensity
        self.duration = duration

    def update(self, dt):
        if self.active:
            self.duration -= dt
            if self.duration <= 0:
                self.active = False
                self.offset_x = 0
                self.offset_y = 0
            else:
                self.offset_x = random.randint(-self.intensity, self.intensity)
                self.offset_y = random.randint(-self.intensity, self.intensity)


class NumberPopup:
    """数字弹出效果"""

    def __init__(self, x, y, text, color):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.velocity_y = -2
        self.life = 1000
        self.alpha = 255

    def update(self, dt):
        self.y += self.velocity_y
        self.life -= dt
        self.alpha = int(255 * (self.life / 1000))

    def render(self, screen):
        font = pygame.font.Font(None, 28)
        text_surface = font.render(self.text, True, self.color)
        text_surface.set_alpha(self.alpha)
        screen.blit(text_surface, (self.x, self.y))
```

### 3.4 UI Layer - UI层

```python
class HUD:
    """游戏抬头显示"""

    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.score = 0
        self.combo = 0
        self.multiplier = 1
        self.powerups = []

    def update(self, score, combo, multiplier, powerups):
        self.score = score
        self.combo = combo
        self.multiplier = multiplier
        self.powerups = powerups

    def render(self, screen):
        # 分数
        score_text = self.font.render(f"分数: {self.score}", True, NEON_YELLOW)
        screen.blit(score_text, (20, 20))

        # 倍率
        if self.multiplier > 1:
            mult_text = self.font.render(f"×{self.multiplier}", True, NEON_PINK)
            screen.blit(mult_text, (20, 50))

        # 连击数
        if self.combo >= 10:
            combo_text = self.font.render(f"连击: {self.combo}", True, NEON_CYAN)
            screen.blit(combo_text, (20, 80))

        # 道具图标
        for i, powerup in enumerate(self.powerups):
            # 渲染道具图标
            pass
```

## 四、数据流设计

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│   Input     │────▶│   Engine     │────▶│  Event Bus      │
│  Handler    │     │   Update     │     │  (发布事件)     │
└─────────────┘     └──────────────┘     └─────────────────┘
                                                │
                    ┌───────────────────────────┼───────────────────────────┐
                    │                           │                           │
                    ▼                           ▼                           ▼
           ┌──────────────┐           ┌──────────────┐           ┌──────────────┐
           │ Score System │           │ Combo System │           │ Effect System│
           │  (计分)      │           │  (连击)      │           │  (效果)      │
           └──────────────┘           └──────────────┘           └──────────────┘
                    │                           │                           │
                    └───────────────────────────┴───────────────────────────┘
                                                │
                                                ▼
                                        ┌──────────────┐
                                        │   Renderer   │
                                        │   (渲染)     │
                                        └──────────────┘
```

## 五、关键设计决策

### 5.1 事件驱动架构
- 所有组件通过事件总线通信，降低耦合
- 便于添加新功能和调试

### 5.2 组件化设计
- 实体继承基类，统一接口
- 道具、障碍物等可自由组合

### 5.3 系统分离
- 游戏逻辑与渲染分离
- 便于单元测试

### 5.4 扩展性
- 新游戏只需继承 GameEngine
- 复用 core/components/systems

## 六、接口规范

### 6.1 Entity 必须实现
```python
def update(self, dt): pass
def render(self, screen): pass
def get_rect(self) -> pygame.Rect: pass
def is_off_screen(self) -> bool: pass
```

### 6.2 System 必须实现
```python
def update(self, dt): pass
def render(self, screen): pass
```

### 6.3 State 必须实现
```python
def on_enter(): pass
def on_exit(): pass
def update(dt): pass
def render(screen): pass
```

## 七、后续扩展方向

1. **多玩家支持** - 修改 Entity 支持多人
2. **网络对战** - 添加网络层
3. **关卡编辑器** - 数据驱动关卡
4. **存档系统** - 持久化数据
5. **成就系统** - 目标激励

---

**文档版本**: v1.0
**创建日期**: 2026-05-07
**状态**: 架构设计完成
