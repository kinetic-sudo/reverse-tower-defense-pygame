"""Monster spawning system"""

import random
from config import *
from src.entities.monster import Monster

class SpawningSystem:
    """Manages monster spawning and waves"""
    
    def __init__(self, game):
        self.game = game
        self.wave_active = False
        self.wave_complete = True
        self.spawn_queue = []
        self.spawn_timer = 0
        self.spawn_interval = 1.0  # Seconds between spawns
    
    def start_wave(self):
        """Start a new wave of monsters"""
        if not self.wave_complete:
            return
        
        self.wave_active = True
        self.wave_complete = False
        self.spawn_queue = self.generate_wave()
        self.spawn_timer = 0
    
    def generate_wave(self):
        """Generate monsters for current wave"""
        wave_num = self.game.wave_number
        spawn_count = 5 + wave_num * 2
        
        # Get evolved monsters from evolution system
        evolved_monsters = self.game.evolution_system.get_evolved_population()
        
        queue = []
        if evolved_monsters:
            # Use evolved monsters
            for _ in range(spawn_count):
                monster_data = random.choice(evolved_monsters)
                queue.append(monster_data)
        else:
            # Use default monsters
            for _ in range(spawn_count):
                queue.append({'genes': Monster.default_genes()})
        
        return queue
    
    def update(self, dt):
        """Update spawning"""
        if not self.wave_active:
            return
        
        self.spawn_timer += dt
        
        # Spawn next monster
        if self.spawn_queue and self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self.spawn_next_monster()
        
        # Check if wave complete
        if not self.spawn_queue and len(self.game.monsters) == 0:
            self.wave_active = False
            self.wave_complete = True
    
    def spawn_next_monster(self):
        """Spawn the next monster in queue"""
        if not self.spawn_queue:
            return
        
        monster_data = self.spawn_queue.pop(0)
        
        # Get spawn position from level
        spawn_pos = self.game.level.spawn_point
        if spawn_pos:
            x = spawn_pos[0] * GRID_SIZE + GRID_SIZE // 2
            y = spawn_pos[1] * GRID_SIZE + GRID_SIZE // 2
            
            # Create monster
            monster = Monster(x, y, monster_data.get('genes'))
            
            # Set path
            path = self.game.level.get_path()
            monster.set_path(path)
            
            self.game.monsters.append(monster)