import random
from config import SCREEN_WIDTH
from enemy import BasicEnemy, GunnerEnemy, BossEnemy

class WaveSpawner:
    """Manages enemy spawning for each level"""
    
    def __init__(self, level):
        self.level = level
        self.enemies = []
        self.spawn_queue = []
        self.spawn_timer = 0
        self.current_spawn_index = 0
        self.level_complete = False
        self.boss_minion_timer = 0
        
        # Setup level configuration
        self.setup_level(level)
    
    def setup_level(self, level):
        """Configure spawning for the given level"""
        self.enemies.clear()
        self.spawn_queue.clear()
        self.current_spawn_index = 0
        self.level_complete = False
        self.spawn_timer = 0
        
        if level == 1:
            self.setup_level_1()
        elif level == 2:
            self.setup_level_2()
        elif level == 3:
            self.setup_level_3()
        elif level == 4:
            self.setup_level_4()
        elif level == 5:
            self.setup_level_5()
        elif level == 6:
            self.setup_level_6()
        elif level == 7:
            self.setup_level_7()
        elif level == 8:
            self.setup_level_8()
        elif level == 9:
            self.setup_level_9()
        elif level == 10:
            self.setup_level_10()
    
    def setup_level_1(self):
        """Level 1 - Tutorial: 5 basic enemies spawning with less delay"""
        # Enemies spawn at top and come down in random clusters
        for i in range(5):
            spawn_time = i * 1.0
            # Random cluster around a random center position
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))  # Keep in bounds
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 100, 1.5)))
    
    def setup_level_2(self):
        """Level 2 - Slightly Faster: 8 basic enemies spawning in waves"""
        # First wave of 4
        for i in range(4):
            spawn_time = i * 0.5
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 150, 1.5, 'enemy2.png')))
        # Second wave of 4
        for i in range(4):
            spawn_time = 2.5 + (i * 0.5)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 150, 1.5, 'enemy2.png')))
    
    def setup_level_3(self):
        """Level 3 - Formation Flight: 8 enemies in fast pairs"""
        # Rapid waves of pairs from random clusters
        for i in range(4):  # 4 pairs = 8 enemies
            spawn_time = i * 1.0
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            # Left position
            x1 = cluster_x + random.randint(-50, 50)
            x1 = max(0, min(x1, SCREEN_WIDTH - 40))
            # Right position
            x2 = cluster_x + random.randint(-50, 50)
            x2 = max(0, min(x2, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x1, -40, 120, 1.5, 'enemy2.png')))
            self.spawn_queue.append((spawn_time, BasicEnemy(x2, -40, 120, 1.5, 'enemy2.png')))
    
    def setup_level_4(self):
        """Level 4 - Meet the Gunner: 3 Basic + 3 Gunner (6 total)"""
        # All spawn quickly in random clusters
        cluster1_x = random.randint(100, SCREEN_WIDTH - 100)
        cluster2_x = random.randint(100, SCREEN_WIDTH - 100)
        
        self.spawn_queue.append((0, BasicEnemy(cluster1_x + random.randint(-50, 50), -40, 100, 1.5, 'enemy2.png')))
        self.spawn_queue.append((0, BasicEnemy(cluster1_x + random.randint(-50, 50), -40, 100, 1.5, 'enemy2.png')))
        self.spawn_queue.append((0, BasicEnemy(cluster2_x + random.randint(-50, 50), -40, 100, 1.5, 'enemy2.png')))
        self.spawn_queue.append((0.5, GunnerEnemy(cluster1_x + random.randint(-50, 50), -40, 100, 2.0, 300, 'enemy2.png')))
        self.spawn_queue.append((0.5, GunnerEnemy(cluster2_x + random.randint(-50, 50), -40, 100, 2.0, 300, 'enemy2.png')))
        self.spawn_queue.append((1.0, GunnerEnemy(random.randint(100, SCREEN_WIDTH - 100) + random.randint(-50, 50), -40, 100, 2.0, 300, 'enemy2.png')))
    
    def setup_level_5(self):
        """Level 5 - Mixed Threats: 4 Basic + 4 Gunner (8 total)"""
        # Gunners spawn first in clusters
        for i in range(4):
            spawn_time = i * 0.3
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, GunnerEnemy(x, -40, 100, 1.8, 300, 'enemy2.png')))
        # Basics spawn next in clusters
        for i in range(4):
            spawn_time = 1.5 + (i * 0.3)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 100, 1.5, 'enemy2.png')))
    
    def setup_level_6(self):
        """Level 6 - All Gunners: 6 GunnerEnemies"""
        for i in range(6):
            spawn_time = i * 0.3
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, GunnerEnemy(x, -40, 100, 1.8, 300, 'enemy2.png')))
    
    def setup_level_7(self):
        """Level 7 - Faster Basics: 10 BasicEnemy"""
        # Two waves of 5 fast enemies in random clusters
        for i in range(5):
            spawn_time = i * 0.4
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 180, 1.2, 'enemy2.png')))
        for i in range(5):
            spawn_time = 2.5 + (i * 0.4)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 180, 1.2, 'enemy2.png')))
    
    def setup_level_8(self):
        """Level 8 - Fast Gunners: 6 GunnerEnemies"""
        for i in range(6):
            spawn_time = i * 0.2
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, GunnerEnemy(x, -40, 160, 1.2, 450, 'enemy2.png')))
    
    def setup_level_9(self):
        """Level 9 - The Gauntlet: 12 enemies total"""
        # Wave 1: 4 Basic
        for i in range(4):
            spawn_time = i * 0.3
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 180, 1.2, 'enemy2.png')))
        
        # Wave 2: 4 Basic + 2 Gunner
        for i in range(4):
            spawn_time = 1.5 + (i * 0.3)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, BasicEnemy(x, -40, 180, 1.2, 'enemy2.png')))
        
        for i in range(2):
            spawn_time = 2.5 + (i * 0.3)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, GunnerEnemy(x, -40, 160, 1.2, 450, 'enemy2.png')))
        
        # Wave 3: 2 Gunner
        for i in range(2):
            spawn_time = 3.5 + (i * 0.3)
            cluster_x = random.randint(100, SCREEN_WIDTH - 100)
            x = cluster_x + random.randint(-50, 50)
            x = max(0, min(x, SCREEN_WIDTH - 40))
            self.spawn_queue.append((spawn_time, GunnerEnemy(x, -40, 160, 1.2, 450, 'enemy2.png')))
    
    def setup_level_10(self):
        """Level 10 - Boss Fight"""
        # Boss spawns at top center
        boss_x = SCREEN_WIDTH // 2 - SCREEN_WIDTH // 12  # Boss is wide
        self.spawn_queue.append((0, BossEnemy(boss_x, -40)))
    
    def update(self, dt):
        """Update spawner and return list of active enemies"""
        # Update spawn timer - count up from level start
        self.spawn_timer += dt
        
        # Spawn enemies when their spawn time is reached
        while self.current_spawn_index < len(self.spawn_queue):
            spawn_time, enemy = self.spawn_queue[self.current_spawn_index]
            
            # Spawn when elapsed time >= spawn time
            if self.spawn_timer >= spawn_time:
                self.enemies.append(enemy)
                self.current_spawn_index += 1
            else:
                break
        
        # Handle boss minion spawning
        if self.enemies and isinstance(self.enemies[0], BossEnemy):
            boss = self.enemies[0]
            if boss.should_spawn_minions():
                # Spawn 2 minions from behind boss
                minion1 = BasicEnemy(boss.x + 30, boss.y - 100, 180)
                minion2 = BasicEnemy(boss.x + boss.width - 70, boss.y - 100, 180)
                self.enemies.append(minion1)
                self.enemies.append(minion2)
                boss.reset_minion_timer()
        
        # Remove dead/off-screen enemies
        self.enemies = [e for e in self.enemies if e.is_alive() and not e.is_off_screen()]
        
        # Check if level is complete (all enemies spawned and defeated)
        if self.current_spawn_index >= len(self.spawn_queue) and len(self.enemies) == 0:
            self.level_complete = True
        
        return self.enemies
    
    def get_enemies(self):
        """Return list of active enemies"""
        return self.enemies
    
    def is_level_complete(self):
        """Check if all enemies defeated"""
        return self.level_complete
