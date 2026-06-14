import pygame
import os
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT,
    PLAYER_START_X, PLAYER_START_Y, PLAYER_SPEED, BULLET_COOLDOWN,
    PLAYER_INVINCIBILITY_TIME, CYAN
)
from bullet import PlayerBullet

class Player:
    """Player ship controller"""
    
    def __init__(self, game_state=None):
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.x = PLAYER_START_X
        self.y = PLAYER_START_Y
        self.speed = PLAYER_SPEED
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        image_path = os.path.join(os.path.dirname(__file__), 'pic', 'player.png')
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path)
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        else:
            self.image = None
        
        self.bullets = []
        self.shoot_cooldown = 0
        self.bullet_cooldown = BULLET_COOLDOWN
        
        self.invincible = False
        self.invincibility_timer = 0
        self.blink_interval = 0.1  # blink every 0.1 seconds
        
        self.game_state = game_state  # Reference to game state for skill access
    
    def update(self, dt, keys):
        """Update player state"""
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed * dt
        
        if self.x < 0:
            self.x = 0
        if self.x + self.width > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH - self.width
        
        self.rect.x = self.x
        self.rect.y = self.y
        
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt
        
        if self.invincible:
            self.invincibility_timer -= dt
            if self.invincibility_timer <= 0:
                self.invincible = False
        
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
    
    def shoot(self):
        """Create a new bullet if cooldown allows"""
        if self.shoot_cooldown <= 0:
            bullet_x = self.x + self.width // 2
            bullet_y = self.y
            
            speed_mult = 1.0
            size_mult = 1.0
            double_bullet_level = 0
            
            if self.game_state:
                speed_mult = self.game_state.get_bullet_speed_multiplier()
                size_mult = self.game_state.get_bullet_size_multiplier()
                double_bullet_level = self.game_state.double_bullet_level
            
            self.bullets.append(PlayerBullet(bullet_x, bullet_y, speed_mult, size_mult))
            
            if double_bullet_level > 0:
                for i in range(double_bullet_level):
                    offset = (i + 1) * 8
                    self.bullets.append(PlayerBullet(bullet_x + offset, bullet_y, speed_mult, size_mult))
            
            self.shoot_cooldown = self.bullet_cooldown
    
    def take_damage(self):
        """Apply invincibility frames"""
        self.invincible = True
        self.invincibility_timer = PLAYER_INVINCIBILITY_TIME
        self.x = PLAYER_START_X
        self.y = PLAYER_START_Y
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """Draw player ship"""
        if not self.invincible or (self.invincibility_timer % (self.blink_interval * 2) < self.blink_interval):
            if self.image:
                screen.blit(self.image, (self.x, self.y))
            else:
                points = [
                    (self.x + self.width // 2, self.y),
                    (self.x, self.y + self.height),
                    (self.x + self.width, self.y + self.height)
                ]
                pygame.draw.polygon(screen, CYAN, points)
                pygame.draw.polygon(screen, (255, 255, 255), points, 2)
        
        for bullet in self.bullets:
            bullet.draw(screen)
    
    def get_bullets(self):
        """Return list of bullets"""
        return self.bullets
    
    def remove_bullet(self, bullet):
        """Remove a bullet"""
        if bullet in self.bullets:
            self.bullets.remove(bullet)
