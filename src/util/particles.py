"""Particle effects system for visual polish"""

import pygame
import math
import random
from config import *

class Particle:
    """Single particle"""
    
    def __init__(self, x, y, vx, vy, color, lifetime, size=2):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size
    
    def update(self, dt):
        """Update particle"""
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60
        self.lifetime -= dt
        return self.lifetime > 0
    
    def render(self, screen):
        """Render particle"""
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        if alpha > 0:
            color_with_alpha = (*self.color[:3], alpha)
            particle_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color_with_alpha, (self.size, self.size), self.size)
            screen.blit(particle_surface, (self.x - self.size, self.y - self.size))

class ParticleSystem:
    """Manages particle effects"""
    
    def __init__(self):
        self.particles = []
    
    def create_explosion(self, x, y, color=NEON_ORANGE, count=20):
        """Create explosion effect"""
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(50, 200)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            lifetime = random.uniform(0.3, 0.8)
            size = random.randint(2, 5)
            self.particles.append(Particle(x, y, vx, vy, color, lifetime, size))
    
    def create_hit_effect(self, x, y, color=NEON_RED):
        """Create hit effect"""
        for _ in range(10):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(30, 100)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            lifetime = random.uniform(0.2, 0.5)
            self.particles.append(Particle(x, y, vx, vy, color, lifetime, 2))
    
    def create_sparkle(self, x, y, color=NEON_YELLOW):
        """Create sparkle effect"""
        for _ in range(5):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(20, 60)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            lifetime = random.uniform(0.3, 0.6)
            self.particles.append(Particle(x, y, vx, vy, color, lifetime, 3))
    
    def update(self, dt):
        """Update all particles"""
        self.particles = [p for p in self.particles if p.update(dt)]
    
    def render(self, screen):
        """Render all particles"""
        for particle in self.particles:
            particle.render(screen)

