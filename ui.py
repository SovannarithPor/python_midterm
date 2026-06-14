import pygame
import os
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, YELLOW, GREEN, RED, CYAN,
    FONT_SMALL, FONT_LARGE, FONT_HUGE, SKILL_TYPES, SKILL_BOX_WIDTH, SKILL_BOX_HEIGHT, SKILL_BOX_PADDING
)

class UIManager:
    """Manages all UI rendering"""
    
    def __init__(self):
        self.font_small = pygame.font.Font(None, FONT_SMALL)
        self.font_large = pygame.font.Font(None, FONT_LARGE)
        self.font_huge = pygame.font.Font(None, FONT_HUGE)
        self.level_fade_timer = 0
        self.level_fade_duration = 2.0
        
        shield_path = os.path.join(os.path.dirname(__file__), 'pic', 'shield.png')
        if os.path.exists(shield_path):
            self.shield_image = pygame.image.load(shield_path)
            self.shield_image = pygame.transform.scale(self.shield_image, (30, 30))
        else:
            self.shield_image = None
        
        heart_path = os.path.join(os.path.dirname(__file__), 'pic', 'live.png')
        if os.path.exists(heart_path):
            self.heart_image = pygame.image.load(heart_path)
            self.heart_image = pygame.transform.scale(self.heart_image, (30, 30))
        else:
            self.heart_image = None
        
        menu_bg_path = os.path.join(os.path.dirname(__file__), 'pic', 'mainmenu.jpg')
        if os.path.exists(menu_bg_path):
            self.menu_background = pygame.image.load(menu_bg_path)
            self.menu_background = pygame.transform.scale(self.menu_background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        else:
            self.menu_background = None
    
    def draw_hud(self, screen, game_state):
        """Draw heads-up display (score, lives, level, shields)"""
        score_text = self.font_small.render(f"Score: {game_state.score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        self.draw_visual_lives(screen, game_state.lives)
        
        self.draw_visual_shields(screen, game_state.shields)
        
        level_text = self.font_small.render(f"Level: {game_state.current_level}/10", True, WHITE)
        screen.blit(level_text, (SCREEN_WIDTH - 200, 10))
    
    def draw_visual_lives(self, screen, life_count):
        """Draw lives as visual heart icons in 3 rows (3 hearts per row, max 9 lives)"""
        if not self.heart_image:
            lives_text = self.font_small.render(f"Lives: {life_count}", True, WHITE)
            screen.blit(lives_text, (10, 40))
            return
        
        start_x = 10
        start_y = 40
        heart_size = 30
        spacing = 5
        hearts_per_row = 3
        
        for i in range(min(life_count, 9)):
            row = i // hearts_per_row
            col = i % hearts_per_row
            x = start_x + (col * (heart_size + spacing))
            y = start_y + (row * (heart_size + spacing))
            screen.blit(self.heart_image, (x, y))
    
    def draw_visual_shields(self, screen, shield_count):
        """Draw shields as visual icons in 3 rows (3 shields per row, max 9 shields)"""
        if not self.shield_image:
            shields_text = self.font_small.render(f"Shields: {shield_count}", True, (0, 100, 255))
            screen.blit(shields_text, (10, 150))
            return
        
        start_x = 10
        start_y = 150
        shield_size = 30
        spacing = 5
        shields_per_row = 3
        
        for i in range(min(shield_count, 9)):
            row = i // shields_per_row
            col = i % shields_per_row
            x = start_x + (col * (shield_size + spacing))
            y = start_y + (row * (shield_size + spacing))
            screen.blit(self.shield_image, (x, y))
    
    def draw_level_intro(self, screen, level, delta_time):
        """Draw level intro fade effect"""
        self.level_fade_timer += delta_time
        
        if self.level_fade_timer <= self.level_fade_duration:
            progress = self.level_fade_timer / (self.level_fade_duration / 2)
            if progress > 1:
                progress = 2 - progress
            
            text = self.font_huge.render(f"LEVEL {level}", True, YELLOW)
            
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            
            if progress < 0.5:
                alpha = int(255 * (progress * 2))
            else:
                alpha = int(255 * ((1 - progress) * 2))
            
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            temp_surface.fill(BLACK)
            temp_surface.blit(text, text_rect)
            temp_surface.set_alpha(alpha)
            screen.blit(temp_surface, (0, 0))
            
            return False
        else:
            return True
    
    def draw_level_complete(self, screen, level, score):
        """Draw level complete screen"""
        screen.fill(BLACK)
        
        title_text = self.font_huge.render("LEVEL COMPLETE!", True, GREEN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        screen.blit(title_text, title_rect)
        
        level_text = self.font_large.render(f"Level {level}", True, WHITE)
        level_rect = level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(level_text, level_rect)
        
        score_text = self.font_large.render(f"Score: {score}", True, YELLOW)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(score_text, score_rect)
        
        if level < 10:
            instr_text = self.font_small.render("Click or Press SPACE for Next Level", True, WHITE)
        else:
            instr_text = self.font_small.render("Click or Press SPACE for Congratulations", True, WHITE)
        instr_rect = instr_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(instr_text, instr_rect)
    
    def draw_game_over(self, screen, score):
        """Draw game over screen"""
        screen.fill(BLACK)
        
        title_text = self.font_huge.render("GAME OVER", True, RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        screen.blit(title_text, title_rect)
        
        score_text = self.font_large.render(f"Final Score: {score}", True, YELLOW)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(score_text, score_rect)
        
        restart_text = self.font_small.render("Click or Press SPACE to Restart", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(restart_text, restart_rect)
    
    def draw_congratulations(self, screen, score):
        """Draw congratulations screen (won game)"""
        screen.fill(BLACK)
        
        title_text = self.font_huge.render("CONGRATULATIONS!", True, GREEN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        screen.blit(title_text, title_rect)
        
        msg_text = self.font_large.render("You Beat All 10 Levels!", True, YELLOW)
        msg_rect = msg_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        screen.blit(msg_text, msg_rect)
        
        score_text = self.font_large.render(f"Final Score: {score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        screen.blit(score_text, score_rect)
        
        restart_text = self.font_small.render("Click or Press SPACE to Play Again", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(restart_text, restart_rect)
    
    def reset_level_intro(self):
        """Reset level intro timer"""
        self.level_fade_timer = 0
    
    def draw_skill_selection(self, screen, skills):
        """Draw skill selection screen with 2 random skill boxes
        
        Args:
            screen: pygame screen surface
            skills: list of 2 skill tuples (skill_type, color, name)
        
        Returns:
            list of 2 pygame.Rect objects for the skill boxes (for click detection)
        """
        screen.fill(BLACK)
        
        title_text = self.font_huge.render("SELECT A SKILL", True, YELLOW)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        total_width = (SKILL_BOX_WIDTH * 2) + SKILL_BOX_PADDING
        start_x = (SCREEN_WIDTH - total_width) // 2
        
        skill_rects = []
        
        for idx, (skill_type, color, name) in enumerate(skills):
            box_x = start_x + (idx * (SKILL_BOX_WIDTH + SKILL_BOX_PADDING))
            box_y = (SCREEN_HEIGHT - SKILL_BOX_HEIGHT) // 2
            
            skill_rect = pygame.Rect(box_x, box_y, SKILL_BOX_WIDTH, SKILL_BOX_HEIGHT)
            skill_rects.append(skill_rect)
            
            pygame.draw.rect(screen, color, skill_rect, 3)
            pygame.draw.rect(screen, (50, 50, 50), skill_rect)
            
            name_text = self.font_small.render(name, True, WHITE)
            name_rect = name_text.get_rect(center=(box_x + SKILL_BOX_WIDTH // 2, box_y + SKILL_BOX_HEIGHT // 2))
            screen.blit(name_text, name_rect)
        
        instr_text = self.font_small.render("Click on a box or use LEFT/RIGHT arrow + SPACE", True, WHITE)
        instr_rect = instr_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
        screen.blit(instr_text, instr_rect)
        
        return skill_rects
    
    def draw_main_menu(self, screen):
        """Draw main menu with Start, Difficulty, and Exit buttons
        
        Returns:
            dict with button rects: {'start': Rect, 'difficulty': Rect, 'exit': Rect}
        """
        # Draw background
        if self.menu_background:
            screen.blit(self.menu_background, (0, 0))
        else:
            screen.fill(BLACK)
        
        title_text = self.font_huge.render("KHMER STARSHIP", True, CYAN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        subtitle_text = self.font_large.render("10 Levels of Action", True, YELLOW)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 140))
        screen.blit(subtitle_text, subtitle_rect)
        
        button_width = 200
        button_height = 60
        button_x = (SCREEN_WIDTH - button_width) // 2
        
        start_y = 250
        start_rect = pygame.Rect(button_x, start_y, button_width, button_height)
        self._draw_button(screen, start_rect, "START GAME", GREEN)
        
        difficulty_y = start_y + 100
        difficulty_rect = pygame.Rect(button_x, difficulty_y, button_width, button_height)
        self._draw_button(screen, difficulty_rect, "DIFFICULTY", YELLOW)
        
        exit_y = difficulty_y + 100
        exit_rect = pygame.Rect(button_x, exit_y, button_width, button_height)
        self._draw_button(screen, exit_rect, "EXIT", RED)
        
        return {
            'start': start_rect,
            'difficulty': difficulty_rect,
            'exit': exit_rect
        }
    
    def draw_difficulty_menu(self, screen, current_difficulty):
        """Draw difficulty selection menu
        
        Args:
            screen: pygame screen surface
            current_difficulty: current difficulty setting ("Easy", "Normal", "Hard")
        
        Returns:
            dict with difficulty button rects: {'easy': Rect, 'normal': Rect, 'hard': Rect, 'back': Rect}
        """
        # Draw background
        if self.menu_background:
            screen.blit(self.menu_background, (0, 0))
        else:
            screen.fill(BLACK)
        
        title_text = self.font_huge.render("SELECT DIFFICULTY", True, YELLOW)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        button_width = 200
        button_height = 60
        button_x = (SCREEN_WIDTH - button_width) // 2
        
        easy_y = 200
        easy_rect = pygame.Rect(button_x, easy_y, button_width, button_height)
        color = GREEN if current_difficulty == "Easy" else (100, 255, 100)
        self._draw_button(screen, easy_rect, "EASY", color)
        
        normal_y = easy_y + 100
        normal_rect = pygame.Rect(button_x, normal_y, button_width, button_height)
        color = GREEN if current_difficulty == "Normal" else (100, 255, 100)
        self._draw_button(screen, normal_rect, "NORMAL", color)
        
        hard_y = normal_y + 100
        hard_rect = pygame.Rect(button_x, hard_y, button_width, button_height)
        color = RED if current_difficulty == "Hard" else (255, 100, 100)
        self._draw_button(screen, hard_rect, "HARD", color)
        
        # Back button
        back_y = hard_y + 100
        back_rect = pygame.Rect(button_x, back_y, button_width, button_height)
        self._draw_button(screen, back_rect, "BACK", CYAN)
        
        # Info text
        info_text = self.font_small.render("Current: " + current_difficulty, True, YELLOW)
        info_rect = info_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        screen.blit(info_text, info_rect)
        
        return {
            'easy': easy_rect,
            'normal': normal_rect,
            'hard': hard_rect,
            'back': back_rect
        }
    
    def _draw_button(self, screen, rect, text, color):
        """Helper method to draw a button
        
        Args:
            screen: pygame screen surface
            rect: pygame.Rect for button position and size
            text: button text
            color: button color (RGB tuple)
        """
        # Draw button border
        pygame.draw.rect(screen, color, rect, 3)
        
        # Draw button background
        pygame.draw.rect(screen, (30, 30, 30), rect)
        
        # Draw button text
        text_surface = self.font_large.render(text, True, color)
        text_rect = text_surface.get_rect(center=rect.center)
        screen.blit(text_surface, text_rect)
