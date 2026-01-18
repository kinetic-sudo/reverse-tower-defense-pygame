"""Glow and visual effects utilities"""

import pygame
import math
from config import *

def draw_glow_circle(screen, x, y, radius, color, glow_radius=None):
    """Draw a circle with glow effect"""
    if glow_radius is None:
        glow_radius = radius * 1.5
    
    # Create glow surface
    glow_surface = pygame.Surface((int(glow_radius * 4), int(glow_radius * 4)), pygame.SRCALPHA)
    center = int(glow_radius * 2)
    
    # Draw multiple circles for glow
    for i in range(5):
        alpha = max(0, 100 - i * 20)
        r = radius + i * 3
        glow_color = (*color[:3], alpha)
        pygame.draw.circle(glow_surface, glow_color, (center, center), int(r))
    
    screen.blit(glow_surface, (x - glow_radius * 2, y - glow_radius * 2))

def draw_glow_line(screen, start_pos, end_pos, color, width=3, glow_width=None):
    """Draw a line with glow effect"""
    if glow_width is None:
        glow_width = width * 3
    
    # Create glow surface
    dx = end_pos[0] - start_pos[0]
    dy = end_pos[1] - start_pos[1]
    length = math.sqrt(dx * dx + dy * dy)
    
    if length == 0:
        return
    
    # Create surface for glow
    surface_width = int(length + glow_width * 2)
    surface_height = int(glow_width * 2)
    glow_surface = pygame.Surface((surface_width, surface_height), pygame.SRCALPHA)
    
    # Draw glow layers
    for i in range(3):
        alpha = max(0, 150 - i * 50)
        w = width + i * 2
        glow_color = (*color[:3], alpha)
        pygame.draw.line(glow_surface, glow_color, 
                        (glow_width, glow_width), 
                        (length + glow_width, glow_width), w)
    
    # Rotate and blit
    angle = math.degrees(math.atan2(dy, dx))
    rotated = pygame.transform.rotate(glow_surface, -angle)
    rect = rotated.get_rect(center=((start_pos[0] + end_pos[0]) // 2, 
                                     (start_pos[1] + end_pos[1]) // 2))
    screen.blit(rotated, rect)

def draw_glow_rect(screen, rect, color, glow_size=5):
    """Draw a rectangle with glow effect"""
    glow_surface = pygame.Surface((rect.width + glow_size * 2, rect.height + glow_size * 2), pygame.SRCALPHA)
    
    # Draw glow layers
    for i in range(3):
        alpha = max(0, 120 - i * 40)
        offset = glow_size - i
        glow_rect = pygame.Rect(offset, offset, 
                               rect.width + i * 2, rect.height + i * 2)
        glow_color = (*color[:3], alpha)
        pygame.draw.rect(glow_surface, glow_color, glow_rect, border_radius=5)
    
    screen.blit(glow_surface, (rect.x - glow_size, rect.y - glow_size))

def create_glow_surface(size, color, intensity=100):
    """Create a glowing surface"""
    surface = pygame.Surface(size, pygame.SRCALPHA)
    center = (size[0] // 2, size[1] // 2)
    max_radius = min(size) // 2
    
    for i in range(max_radius):
        alpha = max(0, intensity - (intensity * i // max_radius))
        if alpha > 0:
            glow_color = (*color[:3], alpha)
            pygame.draw.circle(surface, glow_color, center, max_radius - i)
    
    return surface

