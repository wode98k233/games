# 游戏优化任务清单

## 资深游戏研发人员实现指南

基于架构设计文档，本文档提供详细的实现任务清单。

---

## 任务优先级说明

| 优先级 | 说明 | 预计时间 |
|--------|------|----------|
| P0 | 核心功能，影响游戏可用性 | 2-4小时 |
| P1 | 重要功能，提升游戏体验 | 4-6小时 |
| P2 | 增强功能，提升游戏品质 | 6-8小时 |
| P3 | 优化功能，可后续迭代 | 视情况 |

---

## P0 - 核心功能（必须实现）

### 任务 1: 重构主游戏类，集成新架构

**目标**: 将现有 `neon-cave-runner/game/game.py` 重构为使用新架构

**具体任务**:
- [ ] 1.1 导入新框架模块
  ```python
  from games.core import EventBus, GameEvents
  from games.components import Player, Trap, RotatingRing, MovingBlock, Crystal, Rune
  from games.systems import ComboSystem, ScoreSystem, EffectSystem, DifficultySystem
  from games.effects import FloatingNumber
  ```

- [ ] 1.2 替换现有属性为系统实例
  ```python
  # 原有
  self.score = 0
  self.game_speed = OBSTACLE_BASE_SPEED

  # 新增
  self.score_system = ScoreSystem()
  self.combo_system = ComboSystem()
  self.effect_system = EffectSystem()
  self.difficulty_system = DifficultySystem()
  self.event_bus = EventBus()
  ```

- [ ] 1.3 实现事件驱动的碰撞检测
  ```python
  def check_collisions(self):
      player_rect = self.player.get_rect()
      for obstacle in self.obstacles:
          if player_rect.colliderect(obstacle.get_rect()):
              self.event_bus.publish(GameEvents.PLAYER_HIT, obstacle)
              return True
      return False
  ```

- [ ] 1.4 订阅关键事件
  ```python
  def subscribe_events(self):
      self.event_bus.subscribe(GameEvents.ITEM_COLLECTED, self.on_item_collected)
      self.event_bus.subscribe(GameEvents.PLAYER_HIT, self.on_player_hit)
  ```

### 任务 2: 实现玩家受伤反馈

**目标**: 添加死亡动画和慢动作效果

**具体任务**:
- [ ] 2.1 添加慢动作效果触发
  ```python
  def on_player_hit(self, data):
      if self.player.take_damage():
          self.effect_system.trigger_slow_motion(300, 0.2)
          self.effect_system.trigger_screen_flash((255, 0, 0), 200)
          self.effect_system.trigger_screen_shake(10, 200)
          # 触发死亡
  ```

- [ ] 2.2 添加爆炸粒子效果
  ```python
  def trigger_death_effects(self):
      x = self.player.x + self.player.width // 2
      y = self.player.y + self.player.height // 2
      self.particle_system.emit(x, y, (255, 0, 255), 20)
  ```

- [ ] 2.3 实现死亡动画序列
  - 玩家闪烁消失
  - 粒子爆炸
  - 屏幕震动
  - 慢动作效果

### 任务 3: 实现收集反馈

**目标**: 添加得分弹出和连击显示

**具体任务**:
- [ ] 3.1 添加得分弹出效果
  ```python
  def on_item_collected(self, data):
      score = self.combo_system.calculate_score(50)
      self.score_system.add_collectible_score(50, self.combo_system.get_multiplier())
      self.combo_system.register_hit()
      self.effect_system.spawn_score_popup(data['x'], data['y'], score)
  ```

- [ ] 3.2 添加连击等级提示
  ```python
  def check_combo_tier(self):
      if self.combo_system.just_reached_tier(10):
          self.effect_system.spawn_combo_popup(400, 200, 10, 2)
          self.effect_system.trigger_screen_flash((255, 0, 255), 100)
  ```

- [ ] 3.3 添加收集粒子效果
  ```python
  def on_crystal_collected(self, x, y):
      self.particle_system.emit(x, y, (255, 255, 0), 8)
  ```

---

## P1 - 重要功能（强烈建议实现）

### 任务 4: 实现道具系统

**目标**: 添加护盾、闪电、磁铁三种道具

**具体任务**:
- [ ] 4.1 添加道具生成逻辑
  ```python
  POWERUP_SPAWN_INTERVAL = 10000  # 10秒
  POWERUP_CHANCE = 0.3  # 30%概率

  def try_spawn_powerup(self, current_time):
      if current_time - self.last_powerup_spawn > POWERUP_SPAWN_INTERVAL:
          if random.random() < POWERUP_CHANCE:
              powerup = PowerUpFactory.create_random(SCREEN_WIDTH, self.game_speed)
              self.powerups.append(powerup)
              self.last_powerup_spawn = current_time
  ```

- [ ] 4.2 添加道具碰撞检测
  ```python
  def check_powerups(self):
      player_rect = self.player.get_rect()
      for powerup in self.powerups[:]:
          if player_rect.colliderect(powerup.get_rect()):
              powerup.apply(self.player, self)
              self.powerups.remove(powerup)
  ```

- [ ] 4.3 实现磁铁吸引逻辑
  ```python
  def update_magnet_attraction(self):
      if self.player.magnet_active:
          for collectible in self.collectibles:
              dx = self.player.x - collectible.x
              dy = self.player.y - collectible.y
              dist = (dx**2 + dy**2)**0.5
              if dist < self.player.magnet_range:
                  collectible.x += dx * 0.1
                  collectible.y += dy * 0.1
  ```

### 任务 5: 实现操作优化

**目标**: 添加惯性移动和冲刺技能

**具体任务**:
- [ ] 5.1 优化玩家移动（已有，需微调）
  - 当前实现已有加速度和摩擦力
  - 验证手感是否流畅

- [ ] 5.2 添加冲刺技能
  ```python
  DASH_SPEED = 15
  DASH_DURATION = 150
  DASH_COOLDOWN = 2000

  def handle_dash(self, keys):
      if self.input_handler.is_just_pressed(pygame.K_LSHIFT):
          if self.player.dash_cooldown <= 0:
              self.player.velocity_y = 0
              # 向上冲刺
              self.player.velocity_y = -DASH_SPEED
              self.player.dash_cooldown = DASH_COOLDOWN
  ```

- [ ] 5.3 添加无敌帧显示
  ```python
  def render_player_invincible(self):
      if self.player.is_invincible:
          # 闪烁效果
          if pygame.time.get_ticks() // 100 % 2:
              # 渲染半透明
              pass
  ```

### 任务 6: 完善 UI 显示

**目标**: 更新 HUD 显示连击、倍率、道具状态

**具体任务**:
- [ ] 6.1 更新游戏 HUD
  ```python
  def render_hud(self):
      self.hud.render(
          self.screen,
          score=self.score_system.get_score(),
          combo=self.combo_system.current_combo,
          multiplier=self.combo_system.get_multiplier(),
          has_shield=self.player.has_shield,
          magnet_active=self.player.magnet_active
      )
  ```

- [ ] 6.2 添加得分飞向动画
  - 收集物品后，分数飞向 HUD 位置

---

## P2 - 增强功能（提升品质）

### 任务 7: 添加背景视差滚动

**目标**: 增加背景层次感

**具体任务**:
- [ ] 7.1 创建多层背景
  ```python
  class ParallaxLayer:
      def __init__(self, speed, elements):
          self.speed = speed
          self.elements = elements

      def update(self, dt):
          for element in self.elements:
              element.x -= self.speed * dt / 16

      def render(self, screen):
          for element in self.elements:
              screen.blit(element.surface, (element.x, element.y))
  ```

- [ ] 7.2 添加水晶装饰
  ```python
  self.background_layers = [
      ParallaxLayer(0.2, self.distant_crystals),
      ParallaxLayer(0.5, self.mid_crystals),
      ParallaxLayer(1.0, self.close_rocks),
  ]
  ```

### 任务 8: 添加音效提示（预留接口）

**目标**: 预留音效接口

**具体任务**:
- [ ] 8.1 定义音效管理器接口
  ```python
  class AudioManager:
      def play_collect(self): pass
      def play_hit(self): pass
      def play_powerup(self): pass
      def play_gameover(self): pass
  ```

- [ ] 8.2 在事件中触发音效
  ```python
  def on_item_collected(self, data):
      self.audio_manager.play_collect()
  ```

### 任务 9: 添加最高分记录

**目标**: 本地保存最高分

**具体任务**:
- [ ] 9.1 使用 json 保存数据
  ```python
  import json

  def save_high_score(self):
      with open('save.json', 'w') as f:
          json.dump({'high_score': self.score_system.get_high_score()}, f)

  def load_high_score(self):
      try:
          with open('save.json', 'r') as f:
              data = json.load(f)
              self.score_system.high_score = data.get('high_score', 0)
      except FileNotFoundError:
          pass
  ```

---

## P3 - 优化功能（可选）

### 任务 10: 添加成就系统

**目标**: 添加里程碑目标

**具体任务**:
- [ ] 10.1 定义成就列表
  ```python
  ACHIEVEMENTS = {
      'first_1000': {'name': '初出茅庐', 'desc': '达到1000分', 'unlocked': False},
      'combo_25': {'name': '连击达人', 'desc': '达到25连击', 'unlocked': False},
      'survive_60s': {'name': '生存专家', 'desc': '存活60秒', 'unlocked': False},
  }
  ```

- [ ] 10.2 检查成就解锁
  ```python
  def check_achievements(self):
      if self.score >= 1000 and not ACHIEVEMENTS['first_1000']['unlocked']:
          ACHIEVEMENTS['first_1000']['unlocked'] = True
          self.show_achievement_popup('first_1000')
  ```

### 任务 11: 添加关卡系统

**目标**: 支持多关卡

**具体任务**:
- [ ] 11.1 定义关卡配置
  ```python
  LEVELS = [
      {'name': '洞穴入口', 'speed': 5, 'obstacle_rate': 0.3},
      {'name': '水晶洞窟', 'speed': 6, 'obstacle_rate': 0.4},
      {'name': '深渊通道', 'speed': 7, 'obstacle_rate': 0.5},
  ]
  ```

- [ ] 11.2 实现关卡切换
  - 通关条件：存活一定时间
  - 切换时显示过渡动画

---

## 实现检查清单

完成每个任务后，请确认：

- [ ] 代码通过语法检查
- [ ] 导入模块正确
- [ ] 事件绑定正确
- [ ] 资源文件存在（如有）
- [ ] 无明显性能问题
- [ ] 游戏可正常启动和游玩

---

## 文件修改清单

| 文件路径 | 主要修改内容 |
|----------|-------------|
| `games/neon-cave-runner/game.py` | 重构为使用新系统 |
| `games/neon-cave-runner/main.py` | 可能需要小幅调整 |
| `games/neon-cave-runner/game/player.py` | 添加技能相关属性 |
| `games/components/powerup.py` | 已有基础实现，需集成 |
| `games/systems/*.py` | 已有实现，需被游戏引用 |
| `games/effects/*.py` | 已有实现，需被游戏引用 |

---

## 测试验证步骤

1. **启动测试**: 游戏可正常启动，显示开始界面
2. **开始游戏**: 按空格后游戏开始运行
3. **移动测试**: 上下/WASD 键控制流畅
4. **收集测试**: 碰到水晶/符文时显示弹出数字
5. **连击测试**: 连续收集验证连击和倍率
6. **受伤测试**: 碰到障碍物触发震屏和慢动作
7. **道具测试**: 拾取道具验证效果
8. **结束测试**: 游戏结束显示分数和重玩选项
9. **性能测试**: 60 FPS 稳定运行

---

**文档版本**: v1.0
**创建日期**: 2026-05-07
**状态**: 任务清单完成
