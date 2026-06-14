"""Shield drops that fall from defeated enemies"""

import pygame
from config import SHIELD_WIDTH, SHIELD_HEIGHT, SHIELD_FALL_SPEED, SCREEN_HEIGHT


class Shield:
    """A shield power-up that falls from defeated enemies"""
    
    def __init__(self, x, y):
        """Initialize a shield drop at position (x, y)"""
        self.x = x
        self.y = y
        self.width = SHIELD_WIDTH
        self.height = SHIELD_HEIGHT
        self.speed = SHIELD_FALL_SPEED  # Falling speed (pixels per second)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.collected = False
    
    def update(self, dt):
        """Update shield position (falling down)"""
        # Fall downward
        self.y += self.speed * dt
        self.rect.topleft = (self.x, self.y)
    
    def is_off_screen(self):
        """Check if shield has fallen off the bottom of the screen"""
        return self.y > SCREEN_HEIGHT
    
    def draw(self, surface):
        """Draw the shield as a blue square with a plus symbol"""
        # Draw blue square background
        pygame.draw.rect(surface, (0, 100, 255), self.rect)
        # Draw white border
        pygame.draw.rect(surface, (255, 255, 255), self.rect, 2)
        
        # Draw plus symbol (shield indicator)
        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2
        line_length = self.width // 3
        
        # Horizontal line
        pygame.draw.line(surface, (255, 255, 255), 
                        (center_x - line_length, center_y),
                        (center_x + line_length, center_y), 2)
        # Vertical line
        pygame.draw.line(surface, (255, 255, 255),
                        (center_x, center_y - line_length),
                        (center_x, center_y + line_length), 2)
