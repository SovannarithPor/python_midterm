import pygame
from config import (
    PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT, PLAYER_BULLET_SPEED,
    ENEMY_BULLET_WIDTH, ENEMY_BULLET_HEIGHT,
    SCREEN_HEIGHT, SCREEN_WIDTH, YELLOW, RED, CYAN
)

class Bullet:
    """Base bullet class"""
    
    def __init__(self, x, y, speed, width, height, color, is_player=True):
        self.x = x
        self.y = y
        self.speed = speed
        self.width = width
        self.height = height
        self.color = color
        self.is_player = is_player
        self.rect = pygame.Rect(x, y, width, height)
    
    def update(self, dt):
        """Update bullet position"""
        if self.is_player:
            self.y -= self.speed * dt
        else:
            self.y += self.speed * dt
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """Draw bullet on screen"""
        pygame.draw.rect(screen, self.color, self.rect)
    
    def is_off_screen(self):
        """Check if bullet is off screen"""
        if self.is_player:
            return self.y < -self.height
        else:
            return self.y > SCREEN_HEIGHT + self.height
    
    def collides_with(self, rect):
        """Check collision with a rectangle"""
        return self.rect.colliderect(rect)


class PlayerBullet(Bullet):
    """Player bullet - shoots upward"""
    
    def __init__(self, x, y, speed_multiplier=1.0, size_multiplier=1.0):
        width = int(PLAYER_BULLET_WIDTH * size_multiplier)
        height = int(PLAYER_BULLET_HEIGHT * size_multiplier)
        speed = int(PLAYER_BULLET_SPEED * speed_multiplier)
        
        super().__init__(
            x - width // 2,
            y,
            speed,
            width,
            height,
            YELLOW,
            is_player=True
        )


class EnemyBullet(Bullet):
    """Enemy bullet - shoots downward"""
    
    def __init__(self, x, y, speed):
        super().__init__(
            x - ENEMY_BULLET_WIDTH // 2,
            y,
            speed,
            ENEMY_BULLET_WIDTH,
            ENEMY_BULLET_HEIGHT,
            RED,
            is_player=False
        )


class HomingMissile(Bullet):
    """Homing missile for boss phase 2"""
    
    def __init__(self, x, y, speed, player_x, player_y):
        super().__init__(
            x - ENEMY_BULLET_WIDTH // 2,
            y,
            speed,
            ENEMY_BULLET_WIDTH,
            ENEMY_BULLET_HEIGHT,
            CYAN,
            is_player=False
        )
        self.target_x = player_x
        self.target_y = player_y
        self.acceleration = 200  # pixels per second squared
    
    def update(self, dt, player_x=None, player_y=None):
        """Update homing missile position and track player"""
        if player_x is not None and player_y is not None:
            self.target_x = player_x
            self.target_y = player_y
        
        # Calculate direction to target
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        distance = (dx**2 + dy**2)**0.5
        
        if distance > 0:
            # Normalize direction and apply speed
            dx /= distance
            dy /= distance
            self.x += dx * self.speed * dt
            self.y += dy * self.speed * dt
        
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """Draw missile as a small diamond shape"""
        # Draw as cyan diamond
        points = [
            (self.x + self.width // 2, self.y),  # top
            (self.x + self.width, self.y + self.height // 2),  # right
            (self.x + self.width // 2, self.y + self.height),  # bottom
            (self.x, self.y + self.height // 2)  # left
        ]
        pygame.draw.polygon(screen, self.color, points)
