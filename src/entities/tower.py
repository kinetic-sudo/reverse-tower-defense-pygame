"""Tower entity (enemy defenses)"""

import pygame
import math
from config import *
from src.entities.projectile import Projectile
from src.util.glow_effects import draw_glow_circle, draw_glow_line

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
        self.rotation_angle = 0.0
        self.pulse_time = 0.0
        
    def update(self, dt, monsters):
        """Update tower state and firing"""
        self.pulse_time += dt * 2
        
        # Decrease cooldown
        if self.fire_cooldown > 0:
            self.fire_cooldown -= 1
        
        # Find target
        self.target = self.find_target(monsters)
        
        # Update rotation to face target
        if self.target:
            dx = self.target.x - self.x
            dy = self.target.y - self.y
            self.rotation_angle = math.atan2(dy, dx)
        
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
        """Render the tower with modern futuristic design"""
        # Draw range circle (subtle glow when targeting)
        if self.target:
            range_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pulse = int(40 + 20 * math.sin(self.pulse_time))
            pygame.draw.circle(range_surface, (*TOWER_GLOW[:3], pulse), 
                             (int(self.x), int(self.y)), self.range)
            screen.blit(range_surface, (0, 0))
        
        # Draw tower base - futuristic hexagonal design
        base_size = GRID_SIZE - 8
        
        # Base glow
        glow_surface = pygame.Surface((base_size * 2, base_size * 2), pygame.SRCALPHA)
        glow_intensity = int(80 + 30 * math.sin(self.pulse_time))
        pygame.draw.circle(glow_surface, (*TOWER_GLOW[:3], glow_intensity), 
                          (base_size, base_size), base_size // 2)
        screen.blit(glow_surface, (self.x - base_size, self.y - base_size))
        
        # Main base - dark metallic
        base_rect = pygame.Rect(
            self.x - base_size // 2,
            self.y - base_size // 2,
            base_size,
            base_size
        )
        pygame.draw.rect(screen, TOWER_BASE_COLOR, base_rect, border_radius=4)
        pygame.draw.rect(screen, (60, 60, 80), base_rect, 2, border_radius=4)
        
        # Corner accents
        corner_size = 4
        corners = [
            (base_rect.left, base_rect.top),
            (base_rect.right, base_rect.top),
            (base_rect.left, base_rect.bottom),
            (base_rect.right, base_rect.bottom)
        ]
        for cx, cy in corners:
            pygame.draw.circle(screen, TOWER_CORE, (cx, cy), corner_size)
        
        # Tower core - pulsing cyan
        core_size = int(10 + 2 * math.sin(self.pulse_time * 2))
        pygame.draw.circle(screen, TOWER_CORE, (int(self.x), int(self.y)), core_size)
        pygame.draw.circle(screen, BRIGHT_WHITE, (int(self.x), int(self.y)), core_size, 2)
        
        # Inner core pulse
        inner_size = int(4 + 2 * math.sin(self.pulse_time * 3))
        pygame.draw.circle(screen, NEON_CYAN, (int(self.x), int(self.y)), inner_size)
        
        # Draw targeting laser when firing
        if self.target:
            # Glowing laser line
            draw_glow_line(screen, 
                          (int(self.x), int(self.y)),
                          (int(self.target.x), int(self.target.y)),
                          NEON_RED, width=2, glow_width=4)