# Game Configuration and Constants
import pygame

# Screen Settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
LIGHT_GREEN = (100, 255, 100)
LIGHT_RED = (255, 100, 100)
DARK_GRAY = (50, 50, 50)

# Player Settings
PLAYER_WIDTH = 30
PLAYER_HEIGHT = 40
PLAYER_START_X = SCREEN_WIDTH // 2 - PLAYER_WIDTH // 2
PLAYER_START_Y = SCREEN_HEIGHT - 70
PLAYER_SPEED = 300  # pixels per second
PLAYER_LIVES = 3
PLAYER_SHIELDS = 3  # Starting shields
PLAYER_INVINCIBILITY_TIME = 1.5  # seconds
BULLET_COOLDOWN = 0.2  # seconds between shots

# Bullet Settings
PLAYER_BULLET_WIDTH = 5
PLAYER_BULLET_HEIGHT = 15
PLAYER_BULLET_SPEED = 800  # pixels per second
ENEMY_BULLET_WIDTH = 8
ENEMY_BULLET_HEIGHT = 15

# Shield Drop Settings
SHIELD_WIDTH = 20
SHIELD_HEIGHT = 20
SHIELD_FALL_SPEED = 150  # pixels per second (falling speed)

# Enemy Settings - Basic
BASIC_ENEMY_WIDTH = 30
BASIC_ENEMY_HEIGHT = 30
BASIC_ENEMY_HEALTH = 1  # One-shot kill for early levels
BASIC_ENEMY_SCORE = 100

# Enemy Settings - Gunner
GUNNER_ENEMY_WIDTH = 30
GUNNER_ENEMY_HEIGHT = 30
GUNNER_ENEMY_HEALTH = 2  # Two-shot kill
GUNNER_ENEMY_SCORE = 100

# Boss Settings
BOSS_WIDTH = 180
BOSS_HEIGHT = 120
BOSS_HEALTH = 30  # Boss requires 30 hits - significantly buffed
BOSS_SCORE = 1500

# Scoring
ENEMY_DESTROYED_POINTS = 100
BOSS_BONUS_POINTS = 1000

# UI Settings
FONT_SMALL = 24
FONT_LARGE = 36
FONT_HUGE = 48

# Skill System
SKILL_TYPES = {
    'life': {'name': 'Get 1 Life', 'color': (0, 200, 100)},
    'double_bullet': {'name': '+1 Bullet', 'color': (255, 165, 0)},
    'bullet_speed': {'name': 'Speed of Bullet', 'color': (100, 149, 237)},
    'bullet_size': {'name': 'Larger Bullet', 'color': (255, 215, 0)}
}
SKILL_BOX_WIDTH = 150
SKILL_BOX_HEIGHT = 100
SKILL_BOX_PADDING = 50
