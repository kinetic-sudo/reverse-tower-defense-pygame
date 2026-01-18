"""Combat system managing damage and effects"""

import math
from config import *

class CombatSystem:
    """Manages combat interactions"""
    
    def __init__(self, game):
        self.game = game
        self.damage_effects = []
    
    def update(self, dt):
        """Update combat effects"""
        # Update tower firing
        for tower in self.game.towers:
            projectile = tower.update(dt, self.game.monsters)
            if projectile:
                self.game.projectiles.append(projectile)
        
        # Update damage effects
        for effect in self.damage_effects[:]:
            effect['lifetime'] -= dt
            if effect['lifetime'] <= 0:
                self.damage_effects.remove(effect)
    
    def apply_damage(self, monster, damage, source=None):
        """Apply damage to a monster"""
        killed = monster.take_damage(damage)
        
        # Create damage effect
        self.damage_effects.append({
            'x': monster.x,
            'y': monster.y,
            'damage': damage,
            'lifetime': 0.5
        })
        
        # Create particle explosion if killed
        if killed:
            self.game.particle_system.create_explosion(monster.x, monster.y, NEON_RED, 15)
        else:
            self.game.particle_system.create_hit_effect(monster.x, monster.y, NEON_ORANGE)
        
        return killed
    
    def calculate_damage(self, base_damage, armor):
        """Calculate actual damage after armor"""
        return max(1, base_damage - armor)
    
    def get_monsters_in_range(self, x, y, range_val):
        """Get all monsters within range of a point"""
        monsters = []
        for monster in self.game.monsters:
            dist = math.sqrt((monster.x - x)**2 + (monster.y - y)**2)
            if dist <= range_val:
                monsters.append(monster)
        return monsters