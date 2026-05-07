# 霓虹洞穴探险 - 设计规格

## Why

用户需要一个简单但视觉效果出众的横版跑酷游戏。采用"赛博魔幻"风格——发光的地下洞穴场景，融合霓虹灯光和奇幻魔法元素，让玩家在视觉上获得强烈的冲击感，同时保持上手门槛低、玩法直接。

## What Changes

- 创建 `/games/neon-cave-runner/` 作为首个游戏项目目录
- 使用 Python + Pygame 实现像素风格横版跑酷游戏
- 视觉风格：深色背景 + 霓虹蓝紫粉色调 + 魔法水晶发光效果
- 核心玩法：无限跑酷 + 躲避障碍 + 收集水晶

## Impact

- Affected specs: 新增游戏框架架构
- Affected code: 创建 `games/neon-cave-runner/` 目录及核心游戏文件

## ADDED Requirements

### Requirement: 游戏窗口与渲染
游戏应使用 800x600 像素窗口运行，采用 60 FPS 刷新率

#### Scenario: 游戏启动
- **WHEN** 玩家启动游戏
- **THEN** 屏幕显示 800x600 窗口，背景为深色洞穴

### Requirement: 玩家角色
玩家控制一个发光的小人，在屏幕左侧固定位置上下移动

#### Scenario: 玩家控制
- **WHEN** 玩家按下上/下方向键或 W/S 键
- **THEN** 角色向上/下移动，松手后角色位置保持

### Requirement: 障碍物生成
障碍物从屏幕右侧向左移动，类型包括：
- 能量陷阱（静态方块）
- 旋转光环（圆形旋转障碍）
- 移动方块（上下移动的障碍）

#### Scenario: 障碍物移动
- **WHEN** 游戏进行中
- **THEN** 障碍物持续从右向左移动，速度随时间逐渐加快

### Requirement: 收集物品
场景中出现发光的水晶碎片和魔法符文

#### Scenario: 收集物品
- **WHEN** 玩家碰撞到收集物品
- **THEN** 得分增加，显示收集特效

### Requirement: 碰撞检测
玩家碰到障碍物时游戏结束

#### Scenario: 碰撞结束
- **WHEN** 玩家与障碍物发生碰撞
- **THEN** 游戏停止，显示最终得分，提供重新开始选项

### Requirement: 计分系统
- 存活时间增加分数
- 收集水晶增加额外分数

### Requirement: 游戏状态
包含开始界面、游戏进行中、游戏结束三种状态

## MODIFIED Requirements

无

## REMOVED Requirements

无

## Technical Stack

- Python 3.x
- Pygame (像素图形渲染、输入处理、碰撞检测)
- 目录结构：
  ```
  games/
  └── neon-cave-runner/
      ├── main.py          # 游戏入口
      ├── game/            # 游戏核心代码
      │   ├── __init__.py
      │   ├── constants.py # 常量定义
      │   ├── player.py    # 玩家类
      │   ├── obstacle.py  # 障碍物类
      │   ├── collectible.py # 收集物品类
      │   └── game.py      # 游戏主循环
      └── assets/          # 资源文件（可选）
          └── sprites/     # 精灵图片
  ```
