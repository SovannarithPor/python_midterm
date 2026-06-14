from config import PLAYER_LIVES, PLAYER_SHIELDS

class GameState:
    """Manages persistent game state across levels"""
    
    def __init__(self):
        self.difficulty = "Normal"  # "Easy", "Normal", "Hard"
        self.reset()
    
    def reset(self):
        """Reset game state for a new game"""
        self.score = 0
        self.lives = PLAYER_LIVES
        self.shields = PLAYER_SHIELDS  # Starting shields
        self.current_level = 1
        self.game_over = False
        self.level_complete = False
        self.won_game = False
        
        # Skill system - tracks skill levels for stacking
        self.double_bullet_level = 0  # 0 = off, 1+ = add extra bullets per level
        self.bullet_speed_level = 0   # 0 = 1.0x, 1+ = increase multiplier
        self.bullet_size_level = 0    # 0 = 1.0x, 1+ = increase multiplier
    
    def add_score(self, points):
        """Add points to the score"""
        self.score += points
    
    def lose_life(self):
        """Lose one life"""
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
        return self.lives > 0
    
    def add_shield(self, amount=1):
        """Add shields to the player (max 6)"""
        self.shields = min(self.shields + amount, 6)
    
    def add_life(self, amount=1):
        """Add lives to the player (max 3)"""
        self.lives = min(self.lives + amount, 3)
    
    def use_shield(self):
        """Use one shield (returns True if successful)"""
        if self.shields > 0:
            self.shields -= 1
            return True
        return False
    
    def next_level(self):
        """Progress to next level"""
        if self.current_level < 10:
            self.current_level += 1
            self.level_complete = False
            return True
        else:
            # Game won!
            self.won_game = True
            return False
    
    def complete_level(self):
        """Mark current level as complete"""
        self.level_complete = True
    
    def apply_skill(self, skill_type):
        """Apply a skill to the player - skills stack when selected multiple times"""
        if skill_type == 'life':
            self.lives = min(self.lives + 1, 10)  # Cap at 10 lives
        elif skill_type == 'double_bullet':
            self.double_bullet_level += 1  # Stack: each level adds more bullets
        elif skill_type == 'bullet_speed':
            self.bullet_speed_level += 1  # Stack: each level increases speed
        elif skill_type == 'bullet_size':
            self.bullet_size_level += 1  # Stack: each level increases size
    
    def get_bullet_speed_multiplier(self):
        """Calculate bullet speed multiplier from level (stacks multiplicatively)"""
        if self.bullet_speed_level == 0:
            return 1.0
        return 1.0 + (self.bullet_speed_level * 0.5)  # Level 1 = 1.5x, Level 2 = 2.0x, Level 3 = 2.5x
    
    def get_bullet_size_multiplier(self):
        """Calculate bullet size multiplier from level (stacks multiplicatively)"""
        if self.bullet_size_level == 0:
            return 1.0
        return 1.0 + (self.bullet_size_level * 0.5)  # Level 1 = 1.5x, Level 2 = 2.0x, Level 3 = 2.5x
    
    def to_dict(self):
        """Export state as dictionary"""
        return {
            'score': self.score,
            'lives': self.lives,
            'current_level': self.current_level,
            'game_over': self.game_over,
            'level_complete': self.level_complete,
            'won_game': self.won_game
        }
