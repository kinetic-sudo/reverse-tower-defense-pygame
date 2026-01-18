"""Base monster class"""

import pygame
import math
from config import *

class Monster:
    """Base class for all monsters"""
    
    def __init__(self, x, y, genes=None):
        self.x = x
        self.y = y
        self.path = []
        self.path_index = 0
        self.reached_goal = False
        
        # Genes define monster characteristics
        self.genes = genes or self.default_genes()
        
        # Stats derived from genes
        self.max_hp = self.genes['hp']
        self.hp = self.max_hp
        self.speed = self.genes['speed']
        self.armor = self.genes['armor']
        self.size = self.genes['size']
        self.color = self.genes['color']
        self.special_ability = self.genes['ability']
        
        # State
        self.velocity_x = 0
        self.velocity_y = 0
        self.fitness = 0
        self.distance_traveled = 0
        
    @staticmethod
    def default_genes():
        """Return default gene configuration"""
        return {
            'hp': MONSTER_BASE_HP,
            'speed': MONSTER_BASE_SPEED,
            'armor': 0,
            'size': 20,
            'color': RED,
            'ability': None
        }
    
    def set_path(self, path):
        """Set the path for this monster to follow"""
        self.path = path
        self.path_index = 0
    
    def update(self, dt):
        """Update monster position and state"""
        if not self.path or self.path_index >= len(self.path):
            self.reached_goal = True
            return
        
        # Get target position
        target = self.path[self.path_index]
        target_x, target_y = target[0] * GRID_SIZE + GRID_SIZE // 2, target[1] * GRID_SIZE + GRID_SIZE // 2
        
        # Calculate direction
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.sqrt(dx * dx + dy * dy)
        
        if dist < 5:
            # Reached waypoint
            self.path_index += 1
            self.distance_traveled += dist
        else:
            # Move towards target
            self.velocity_x = (dx / dist) * self.speed * FPS * dt
            self.velocity_y = (dy / dist) * self.speed * FPS * dt
            
            self.x += self.velocity_x
            self.y += self.velocity_y
            self.distance_traveled += math.sqrt(self.velocity_x**2 + self.velocity_y**2)
        
        # Update fitness based on progress
        self.fitness = self.distance_traveled + (self.hp / self.max_hp) * 100
    
    def take_damage(self, damage):
        """Apply damage to monster"""
        actual_damage = max(1, damage - self.armor)
        self.hp -= actual_damage
        return self.hp <= 0
    
    def render(self, screen):
        """Render the monster"""
        # Draw monster body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)
        
        # Draw HP bar
        bar_width = self.size * 2
        bar_height = 4
        bar_x = self.x - bar_width // 2
        bar_y = self.y - self.size - 10
        
        # Background
        pygame.draw.rect(screen, DARK_GRAY, (bar_x, bar_y, bar_width, bar_height))
        
        # Health
        health_width = int(bar_width * (self.hp / self.max_hp))
        health_color = GREEN if self.hp > self.max_hp * 0.5 else (YELLOW if self.hp > self.max_hp * 0.25 else RED)
        pygame.draw.rect(screen, health_color, (bar_x, bar_y, health_width, bar_height))
    
    def clone(self):
        """Create a copy of this monster with same genes"""
        return Monster(self.x, self.y, self.genes.copy())
    
    def get_genes(self):
        """Return gene dictionary"""
        return self.genes.copy()