"""Tower entity (enemy defenses)"""

import pygame
import math
from config import *
from src.entities.projectile import Projectile

class Tower:
    """Enemy tower that shoots at monsters"""
    
    def __init__(self, grid_x, grid_y, tower_type='basic'):
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.x = grid_x * GRID_SIZE + GRID_SIZE // 2
        self.y = grid_y * GRID_SIZE + GRID_SIZE // 2
        
        self.tower_type = tower_type
        self.range = TOWER_RANGE
        self.damage = TOWER_DAMAGE
        self.fire_rate = TOWER_FIRE_RATE
        self.fire_cooldown = 0
        
        self.target = None
        self.targeting_priority = 'closest'  # AI can learn to change this
        
    def update(self, dt, monsters):
        """Update tower state and firing"""
        # Decrease cooldown
        if self.fire_cooldown > 0:
            self.fire_cooldown -= 1
        
        # Find target
        self.target = self.find_target(monsters)
        
        # Fire at target
        if self.target and self.fire_cooldown <= 0:
            return self.fire()
        
        return None
    
    def find_target(self, monsters):
        """Find best target based on priority"""
        targets_in_range = []
        
        for monster in monsters:
            dist = math.sqrt((monster.x - self.x)**2 + (monster.y - self.y)**2)
            if dist <= self.range:
                targets_in_range.append((monster, dist))
        
        if not targets_in_range:
            return None
        
        # Apply targeting strategy
        if self.targeting_priority == 'closest':
            return min(targets_in_range, key=lambda x: x[1])[0]
        elif self.targeting_priority == 'weakest':
            return min(targets_in_range, key=lambda x: x[0].hp)[0]
        elif self.targeting_priority == 'strongest':
            return max(targets_in_range, key=lambda x: x[0].hp)[0]
        elif self.targeting_priority == 'fastest':
            return max(targets_in_range, key=lambda x: x[0].speed)[0]
        
        return targets_in_range[0][0]
    
    def fire(self):
        """Fire a projectile at target"""
        self.fire_cooldown = self.fire_rate
        return Projectile(self.x, self.y, self.target, self.damage)
    
    def render(self, screen):
        """Render the tower"""
        # Draw range circle (faded)
        range_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.circle(range_surface, (*GRAY, 30), (int(self.x), int(self.y)), self.range)
        screen.blit(range_surface, (0, 0))
        
        # Draw tower base
        base_size = GRID_SIZE - 10
        rect = pygame.Rect(
            self.x - base_size // 2,
            self.y - base_size // 2,
            base_size,
            base_size
        )
        pygame.draw.rect(screen, DARK_GRAY, rect)
        pygame.draw.rect(screen, WHITE, rect, 2)
        
        # Draw tower top
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), 8)
        
        # Draw firing line to target
        if self.target:
            pygame.draw.line(screen, RED, 
                           (int(self.x), int(self.y)),
                           (int(self.target.x), int(self.target.y)), 1)