"""Projectile fired by towers"""

import pygame
import math
from config import *

class Projectile:
    """Projectile that moves towards a target"""
    
    def __init__(self, x, y, target, damage):
        self.x = x
        self.y = y
        self.target = target
        self.damage = damage
        self.speed = 8.0
        self.active = True
        self.size = 4
        
    def update(self, dt):
        """Update projectile position"""
        if not self.target or self.target.hp <= 0:
            self.active = False
            return
        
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
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
    
    def render(self, screen):
        """Render the projectile"""
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.size)