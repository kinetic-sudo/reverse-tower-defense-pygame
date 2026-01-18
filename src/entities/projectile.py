"""Projectile fired by towers"""

import pygame
import math
from config import *
from src.util.glow_effects import draw_glow_circle

class Projectile:
    """Projectile that moves towards a target"""
    
    def __init__(self, x, y, target, damage):
        self.x = x
        self.y = y
        self.target = target
        self.damage = damage
        self.speed = 12.0  # Faster projectiles
        self.active = True
        self.size = 6
        self.trail = []  # For trail effect
        self.trail_length = 5
        
    def update(self, dt):
        """Update projectile position"""
        if not self.target or self.target.hp <= 0:
            self.active = False
            return
        
        # Add current position to trail
        self.trail.append((self.x, self.y))
        if len(self.trail) > self.trail_length:
            self.trail.pop(0)
        
        # Move towards target
        dx = self.target.x - self.x
        dy = self.target.y - self.y
        dist = math.sqrt(dx * dx + dy * dy)
        
        if dist < 10:
            # Hit target
            self.target.take_damage(self.damage)
            self.active = False
        else:
            # Move towards target
            self.x += (dx / dist) * self.speed * dt * 60
            self.y += (dy / dist) * self.speed * dt * 60
    
    def render(self, screen):
        """Render the projectile with modern laser effect"""
        # Draw trail
        for i, (tx, ty) in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)) * 0.5)
            if alpha > 0:
                trail_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
                trail_size = int(self.size * (i / len(self.trail)))
                pygame.draw.circle(trail_surface, (*NEON_ORANGE, alpha), 
                                 (self.size, self.size), trail_size)
                screen.blit(trail_surface, (tx - self.size, ty - self.size))
        
        # Draw main projectile with glow
        draw_glow_circle(screen, int(self.x), int(self.y), self.size, NEON_ORANGE, self.size * 2)
        
        # Bright core
        pygame.draw.circle(screen, NEON_YELLOW, (int(self.x), int(self.y)), self.size // 2)
        pygame.draw.circle(screen, BRIGHT_WHITE, (int(self.x), int(self.y)), 2)