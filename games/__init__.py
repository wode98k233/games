"""
游戏框架主模块
模块化、可扩展的游戏开发框架
"""

from . import core
from . import components
from . import systems
from . import effects
from . import ui

__all__ = [
    'core',
    'components',
    'systems',
    'effects',
    'ui',
]
