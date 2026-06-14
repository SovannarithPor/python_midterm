import pygame
import sys
import random
import os
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, WHITE,
    PLAYER_START_X, PLAYER_START_Y, SKILL_TYPES
)
from game_state import GameState
from player import Player
from waves import WaveSpawner
from ui import UIManager
from enemy import BossEnemy
from shield import Shield

GAME_STATE_MENU = 0
GAME_STATE_DIFFICULTY_MENU = 1
GAME_STATE_PLAYING = 2
GAME_STATE_LEVEL_INTRO = 3
GAME_STATE_LEVEL_COMPLETE = 4
GAME_STATE_GAME_OVER = 5
GAME_STATE_CONGRATULATIONS = 6
GAME_STATE_SKILL_SELECT = 7

class Game:
    """Main game class"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Khmer Starship - 10 Levels")
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0
        
        self.game_state = GameState()
        self.player = None
        self.wave_spawner = None
        self.ui = UIManager()
        
        self.current_game_state = GAME_STATE_MENU
        self.level_intro_done = False
        self.button_pressed_handled = False
        
        self.menu_button_rects = {}
        self.difficulty_button_rects = {}
        
        self.available_skills = []
        self.selected_skill_index = 0
        self.skill_rects = []
        
        bg_path = os.path.join(os.path.dirname(__file__), 'pic', 'background.jpg')
        if os.path.exists(bg_path):
            self.background = pygame.image.load(bg_path)
            self.background = pygame.transform.scale(self.background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        else:
            self.background = None
    
    def start_new_game(self):
        """Start a new game"""
        self.game_state.reset()
        self.player = Player(self.game_state)
        self.wave_spawner = WaveSpawner(self.game_state.current_level)
        self.shields = []  # List to track active shield drops
        self.current_game_state = GAME_STATE_LEVEL_INTRO
        self.level_intro_done = False
        self.ui.reset_level_intro()
        self.button_pressed_handled = False
    
    def start_next_level(self):
        """Load next level"""
        if self.game_state.current_level >= 10:
            self.current_game_state = GAME_STATE_CONGRATULATIONS
        else:
            self.game_state.next_level()
            all_skills = list(SKILL_TYPES.items())
            self.available_skills = random.sample(all_skills, 2)
            self.selected_skill_index = 0
            self.current_game_state = GAME_STATE_SKILL_SELECT
            self.button_pressed_handled = False
    
    def apply_skill_and_start_level(self):
        """Apply selected skill and start the level"""
        skill_type = self.available_skills[self.selected_skill_index][0]
        self.game_state.apply_skill(skill_type)
        
        self.wave_spawner = WaveSpawner(self.game_state.current_level)
        self.player = Player(self.game_state)  # Reset player position with updated skills
        self.shields = []  # Reset shields for new level
        self.current_game_state = GAME_STATE_LEVEL_INTRO
        self.level_intro_done = False
        self.ui.reset_level_intro()
        self.button_pressed_handled = False
    
    def handle_input(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if self.current_game_state == GAME_STATE_MENU:
                    if event.key == pygame.K_SPACE:
                        self.start_new_game()
                
                elif self.current_game_state == GAME_STATE_DIFFICULTY_MENU:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_BACKSPACE:
                        self.current_game_state = GAME_STATE_MENU
                
                if self.current_game_state == GAME_STATE_PLAYING:
                    if event.key == pygame.K_SPACE:
                        self.player.shoot()
                    elif event.key == pygame.K_ESCAPE:
                        self.current_game_state = GAME_STATE_MENU
                    elif event.key == pygame.K_LEFT and self.current_game_state == GAME_STATE_SKILL_SELECT:
                        self.selected_skill_index = (self.selected_skill_index - 1) % len(self.available_skills)
                    elif event.key == pygame.K_RIGHT and self.current_game_state == GAME_STATE_SKILL_SELECT:
                        self.selected_skill_index = (self.selected_skill_index + 1) % len(self.available_skills)
                
                elif self.current_game_state == GAME_STATE_LEVEL_INTRO:
                    if event.key == pygame.K_ESCAPE:
                        self.current_game_state = GAME_STATE_MENU
                
                elif self.current_game_state == GAME_STATE_SKILL_SELECT:
                    if event.key == pygame.K_SPACE:
                        if not self.button_pressed_handled:
                            self.apply_skill_and_start_level()
                            self.button_pressed_handled = True
                    elif event.key == pygame.K_ESCAPE:
                        self.current_game_state = GAME_STATE_MENU
                    elif event.key == pygame.K_LEFT:
                        self.selected_skill_index = (self.selected_skill_index - 1) % len(self.available_skills)
                    elif event.key == pygame.K_RIGHT:
                        self.selected_skill_index = (self.selected_skill_index + 1) % len(self.available_skills)
                
                elif self.current_game_state in [GAME_STATE_LEVEL_COMPLETE, 
                                                  GAME_STATE_GAME_OVER, 
                                                  GAME_STATE_CONGRATULATIONS]:
                    if event.key == pygame.K_SPACE:
                        if not self.button_pressed_handled:
                            self.handle_screen_input()
                            self.button_pressed_handled = True
                    elif event.key == pygame.K_ESCAPE:
                        self.current_game_state = GAME_STATE_MENU
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                
                if self.current_game_state == GAME_STATE_MENU:
                    if self.menu_button_rects.get('start').collidepoint(mouse_pos):
                        self.start_new_game()
                    elif self.menu_button_rects.get('difficulty').collidepoint(mouse_pos):
                        self.current_game_state = GAME_STATE_DIFFICULTY_MENU
                    elif self.menu_button_rects.get('exit').collidepoint(mouse_pos):
                        self.running = False
                
                elif self.current_game_state == GAME_STATE_DIFFICULTY_MENU:
                    if self.difficulty_button_rects.get('easy').collidepoint(mouse_pos):
                        self.game_state.difficulty = "Easy"
                    elif self.difficulty_button_rects.get('normal').collidepoint(mouse_pos):
                        self.game_state.difficulty = "Normal"
                    elif self.difficulty_button_rects.get('hard').collidepoint(mouse_pos):
                        self.game_state.difficulty = "Hard"
                    elif self.difficulty_button_rects.get('back').collidepoint(mouse_pos):
                        self.current_game_state = GAME_STATE_MENU
                
                elif self.current_game_state == GAME_STATE_PLAYING:
                    self.player.shoot()
                
                elif self.current_game_state == GAME_STATE_SKILL_SELECT:
                    for idx, rect in enumerate(self.skill_rects):
                        if rect.collidepoint(mouse_pos):
                            self.selected_skill_index = idx
                            self.apply_skill_and_start_level()
                            break
                
                elif self.current_game_state in [GAME_STATE_LEVEL_COMPLETE, 
                                                 GAME_STATE_GAME_OVER, 
                                                 GAME_STATE_CONGRATULATIONS]:
                    if not self.button_pressed_handled:
                        self.handle_screen_input()
                        self.button_pressed_handled = True
            
            elif event.type == pygame.KEYUP:
                self.button_pressed_handled = False
        
        if self.current_game_state == GAME_STATE_PLAYING:
            keys = pygame.key.get_pressed()
            self.player.update(self.dt, keys)
    
    def handle_screen_input(self):
        """Handle input on pause/complete screens"""
        if self.current_game_state == GAME_STATE_LEVEL_COMPLETE:
            self.start_next_level()
        elif self.current_game_state == GAME_STATE_GAME_OVER:
            self.start_new_game()
        elif self.current_game_state == GAME_STATE_CONGRATULATIONS:
            self.start_new_game()
    
    def update(self):
        """Update game logic"""
        if self.current_game_state == GAME_STATE_LEVEL_INTRO:
            self.level_intro_done = self.ui.draw_level_intro(self.screen, 
                                                              self.game_state.current_level, 
                                                              self.dt)
            if self.level_intro_done:
                self.current_game_state = GAME_STATE_PLAYING
        
        elif self.current_game_state == GAME_STATE_PLAYING:
            self.wave_spawner.update(self.dt)
            enemies = self.wave_spawner.get_enemies()
            
            player_bullets = self.player.get_bullets()
            
            for enemy in enemies:
                enemy.update(self.dt, self.player)
            
            # Check bullet-enemy collisions
            for bullet in player_bullets[:]:
                hit = False
                for enemy in enemies[:]:
                    if bullet.collides_with(enemy.rect):
                        # Hit detected
                        if enemy.take_damage():
                            # Enemy died - drop shield (50% chance) or life (25% chance)
                            drop_chance = random.random()
                            if drop_chance < 0.5:
                                shield = Shield(enemy.x + enemy.width // 2 - 10, enemy.y)
                                self.shields.append(shield)
                            elif drop_chance < 0.75:
                                self.game_state.add_life()
                            enemies.remove(enemy)
                            self.game_state.add_score(enemy.score_value)
                        
                        self.player.remove_bullet(bullet)
                        hit = True
                        break
                
                if hit:
                    continue
            
            for shield in self.shields[:]:
                shield.update(self.dt)
                if shield.is_off_screen():
                    self.shields.remove(shield)
            
            for shield in self.shields[:]:
                if shield.rect.colliderect(self.player.rect):
                    self.game_state.add_shield()
                    self.shields.remove(shield)
            
            for enemy in enemies:
                for enemy_bullet in enemy.get_bullets()[:]:
                    if enemy_bullet.collides_with(self.player.rect):
                        # Player hit
                        if not self.player.invincible:
                            self.player.take_damage()
                            # Shield protects first, then life
                            if not self.game_state.use_shield():
                                # No shields left, lose a life
                                if not self.game_state.lose_life():
                                    self.current_game_state = GAME_STATE_GAME_OVER
                        enemy.bullets.remove(enemy_bullet)
            
            for enemy in enemies:
                if enemy.collides_with(self.player.rect):
                    if not self.player.invincible:
                        self.player.take_damage()
                        # Shield protects first, then life
                        if not self.game_state.use_shield():
                            # No shields left, lose a life
                            if not self.game_state.lose_life():
                                self.current_game_state = GAME_STATE_GAME_OVER
            
            if self.wave_spawner.is_level_complete():
                self.game_state.complete_level()
                self.current_game_state = GAME_STATE_LEVEL_COMPLETE
    
    def draw(self):
        """Draw everything"""
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(BLACK)
        
        if self.current_game_state == GAME_STATE_MENU:
            self.menu_button_rects = self.ui.draw_main_menu(self.screen)
        
        elif self.current_game_state == GAME_STATE_DIFFICULTY_MENU:
            self.difficulty_button_rects = self.ui.draw_difficulty_menu(self.screen, self.game_state.difficulty)
        
        elif self.current_game_state == GAME_STATE_LEVEL_INTRO:
            if self.background:
                self.screen.blit(self.background, (0, 0))
            else:
                self.screen.fill(BLACK)
        
        elif self.current_game_state == GAME_STATE_PLAYING:
            enemies = self.wave_spawner.get_enemies()
            
            for enemy in enemies:
                enemy.draw(self.screen)
            
            for shield in self.shields:
                shield.draw(self.screen)
            
            self.player.draw(self.screen)
            
            self.ui.draw_hud(self.screen, self.game_state)
        
        elif self.current_game_state == GAME_STATE_SKILL_SELECT:
            skills_data = []
            for skill_type, skill_info in self.available_skills:
                skills_data.append((skill_type, skill_info['color'], skill_info['name']))
            
            self.skill_rects = self.ui.draw_skill_selection(self.screen, skills_data)
        
        elif self.current_game_state == GAME_STATE_LEVEL_COMPLETE:
            self.ui.draw_level_complete(self.screen, self.game_state.current_level, 
                                       self.game_state.score)
        
        elif self.current_game_state == GAME_STATE_GAME_OVER:
            self.ui.draw_game_over(self.screen, self.game_state.score)
        
        elif self.current_game_state == GAME_STATE_CONGRATULATIONS:
            self.ui.draw_congratulations(self.screen, self.game_state.score)
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.dt = self.clock.tick(FPS) / 1000.0  # Convert to seconds
            
            self.handle_input()
            self.update()
            self.draw()
        
        pygame.quit()
        sys.exit()

def main():
    """Entry point"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
