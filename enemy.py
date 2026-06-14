import pygame
import random
import math
import os
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    BASIC_ENEMY_WIDTH, BASIC_ENEMY_HEIGHT, BASIC_ENEMY_HEALTH, BASIC_ENEMY_SCORE,
    GUNNER_ENEMY_WIDTH, GUNNER_ENEMY_HEIGHT, GUNNER_ENEMY_HEALTH, GUNNER_ENEMY_SCORE,
    BOSS_WIDTH, BOSS_HEIGHT, BOSS_HEALTH, BOSS_SCORE,
    GREEN, RED, LIGHT_GREEN, LIGHT_RED, WHITE, YELLOW
)
from bullet import EnemyBullet, HomingMissile

class Enemy:
    """Base enemy class"""
    
    def __init__(self, x, y, width, height, speed, health, color, score_value, direction=1, image_file='enemy.png'):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed
        self.health = health
        self.max_health = health
        self.color = color
        self.score_value = score_value
        self.rect = pygame.Rect(x, y, width, height)
        self.bullets = []
        self.direction = direction  # 1 for right, -1 for left
        self.shoot_frequency = 2.0  # Default shoot frequency for basic enemies
        self.shoot_timer = self.shoot_frequency
        self.bullet_speed = 300
        
        image_path = os.path.join(os.path.dirname(__file__), 'pic', image_file)
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path)
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        else:
            self.image = None
        
        self.target_y = 100
        self.is_descending = True
        self.move_timer = 0
        self.move_duration = random.uniform(1.0, 3.0)
    
    def update(self, dt, player=None):
        """Update enemy position - descend then randomly slide left/right"""
        if self.is_descending:
            self.y += self.speed * dt
            
            if self.y >= self.target_y:
                self.y = self.target_y
                self.is_descending = False
                self.direction = random.choice([1, -1])
                self.move_timer = 0
        else:
            self.move_timer += dt
            
            if self.move_timer >= self.move_duration:
                self.direction = random.choice([1, -1])
                self.move_duration = random.uniform(1.0, 3.0)
                self.move_timer = 0
            
            self.x += self.speed * self.direction * dt
            
            if self.x <= 0:
                self.x = 0
                self.direction = 1
            elif self.x + self.width >= SCREEN_WIDTH:
                self.x = SCREEN_WIDTH - self.width
                self.direction = -1
        
        self.rect.x = self.x
        self.rect.y = self.y
        
        # Update shoot timer
        self.shoot_timer -= dt
        if self.shoot_timer <= 0:
            self.shoot()
            self.shoot_timer = self.shoot_frequency
        
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
    
    def take_damage(self, damage=1):
        """Reduce health"""
        self.health -= damage
        return self.health <= 0
    
    def is_alive(self):
        """Check if enemy is still alive"""
        return self.health > 0
    
    def is_off_screen(self):
        """Check if enemy is off screen"""
        return self.y > SCREEN_HEIGHT + self.height
    
    def collides_with(self, rect):
        """Check collision with a rectangle"""
        return self.rect.colliderect(rect)
    
    def draw(self, screen):
        """Draw enemy"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        for bullet in self.bullets:
            bullet.draw(screen)
    
    def get_bullets(self):
        """Return list of bullets"""
        return self.bullets
    
    def shoot(self):
        """Fire a bullet downward - override in subclasses if needed"""
        bullet_x = self.x + self.width // 2
        bullet_y = self.y + self.height
        self.bullets.append(EnemyBullet(bullet_x, bullet_y, self.bullet_speed))


class BasicEnemy(Enemy):
    """Basic enemy - moves left/right and shoots"""
    
    def __init__(self, x, y, speed, shoot_frequency=2.0, image_file='enemy.png'):
        super().__init__(
            x, y,
            BASIC_ENEMY_WIDTH, BASIC_ENEMY_HEIGHT,
            speed,
            BASIC_ENEMY_HEALTH,
            GREEN,
            BASIC_ENEMY_SCORE,
            image_file=image_file
        )
        self.shoot_frequency = shoot_frequency
        self.shoot_timer = shoot_frequency
        self.bullet_speed = 300


class GunnerEnemy(Enemy):
    """Gunner enemy - moves left/right and shoots"""
    
    def __init__(self, x, y, speed, shoot_frequency=2.0, bullet_speed=300, image_file='enemy.png'):
        super().__init__(
            x, y,
            GUNNER_ENEMY_WIDTH, GUNNER_ENEMY_HEIGHT,
            speed,
            GUNNER_ENEMY_HEALTH,
            RED,
            GUNNER_ENEMY_SCORE,
            image_file=image_file
        )
        self.shoot_frequency = shoot_frequency  # seconds between shots
        self.shoot_timer = shoot_frequency
        self.bullet_speed = bullet_speed
    
    def update(self, dt, player=None):
        """Update position and handle shooting"""
        super().update(dt, player)


class BossEnemy(Enemy):
    """Boss enemy - multi-phase attack patterns"""
    
    def __init__(self, x, y):
        super().__init__(
            x, y,
            BOSS_WIDTH, BOSS_HEIGHT,
            200,  # Horizontal movement speed - increased from 150
            BOSS_HEALTH,
            YELLOW,
            BOSS_SCORE,
            image_file='boss.png'
        )
        self.phase = 1  # 3 phases based on health
        self.shoot_timer = 1.5
        self.shoot_frequency = 1.5
        self.homing_missile_cooldown = 0
        self.minion_spawn_timer = 10.0  # Spawn minions more frequently
    
    def update(self, dt, player=None):
        """Update boss position and shooting"""
        # Call parent update for left-right movement and shooting
        super().update(dt, player)
        
        # Determine phase based on health percentage
        health_percent = self.health / self.max_health
        if health_percent > 0.66:
            self.phase = 1
            self.shoot_frequency = 1.5  # Increased fire rate from 2.0
        elif health_percent > 0.33:
            self.phase = 2
            self.shoot_frequency = 1.8  # Increased fire rate from 2.5
        else:
            self.phase = 3
            self.shoot_frequency = 0.9  # Increased fire rate from 1.2
        
        # Update shoot timer
        self.shoot_timer -= dt
        if self.shoot_timer <= 0:
            self.shoot()
            self.shoot_timer = self.shoot_frequency
        
        # Update minion spawn timer
        self.minion_spawn_timer -= dt
        
        # Update homing missile cooldown
        if self.homing_missile_cooldown > 0:
            self.homing_missile_cooldown -= dt
        
        # Update bullets
        for bullet in self.bullets[:]:
            if isinstance(bullet, HomingMissile):
                if player:
                    bullet.update(dt, player.x + player.width // 2, player.y)
                else:
                    bullet.update(dt)
            else:
                bullet.update(dt)
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
    
    def shoot(self):
        """Fire attack pattern based on phase"""
        bullet_x = self.x + self.width // 2
        bullet_y = self.y + self.height
        
        if self.phase == 1:
            # 2-bullet spread shot (reduced from 3)
            offsets = [-30, 30]
            for offset in offsets:
                self.bullets.append(EnemyBullet(bullet_x + offset, bullet_y, 300))  # Increased from 250
        
        elif self.phase == 2:
            # 2-bullet spread shot + 1 homing missile (reduced from 3+2)
            offsets = [-30, 30]
            for offset in offsets:
                self.bullets.append(EnemyBullet(bullet_x + offset, bullet_y, 300))  # Increased from 250
            # Add homing missile
            if self.homing_missile_cooldown <= 0:
                self.bullets.append(HomingMissile(self.x + self.width // 2, bullet_y, 400, 0, 0))  # Increased from 350
                self.homing_missile_cooldown = 2.0  # Faster spawn from 2.5
        
        elif self.phase == 3:
            # 3-bullet spread shot (reduced from 5)
            offsets = [-30, 0, 30]
            for offset in offsets:
                self.bullets.append(EnemyBullet(bullet_x + offset, bullet_y, 400))  # Increased from 350
    
    def should_spawn_minions(self):
        """Check if it's time to spawn minion support"""
        return self.minion_spawn_timer <= 0
    
    def reset_minion_timer(self):
        """Reset minion spawn timer"""
        self.minion_spawn_timer = 10.0
    5.0  # Minions spawn less frequently
    def draw(self, screen):
        """Draw boss with health bar"""
        # Draw boss image or fallback to rectangle
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            # Fallback to yellow rectangle if image not found
            pygame.draw.rect(screen, self.color, self.rect)
            pygame.draw.rect(screen, WHITE, self.rect, 3)
        
        # Draw health bar above boss
        bar_width = self.width
        bar_height = 15
        bar_x = self.x
        bar_y = self.y - 25
        
        # Background (red)
        pygame.draw.rect(screen, RED, (bar_x, bar_y, bar_width, bar_height))
        
        # Health (green)
        health_percent = self.health / self.max_health
        health_width = bar_width * health_percent
        pygame.draw.rect(screen, GREEN, (bar_x, bar_y, health_width, bar_height))
        
        # Border
        pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(screen)
        
        # Draw phase indicator
        font = pygame.font.Font(None, 24)
        phase_text = font.render(f"Phase {self.phase}", True, WHITE)
        screen.blit(phase_text, (self.x, self.y + self.height + 5))
