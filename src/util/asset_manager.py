"""Asset manager for loading and generating game sprites"""

import pygame
import math
from config import *

class AssetManager:
    """Manages game assets including sprites"""
    
    def __init__(self):
        self.sprites = {}
        self._generate_monster_sprites()
    
    def _generate_monster_sprites(self):
        """Generate programmatic sprites for each monster type"""
        
        # Speed Monster - Sleek, streamlined with motion effect
        self.sprites['speed'] = self._create_speed_sprite()
        
        # Tank Monster - Large, bulky, armored
        self.sprites['tank'] = self._create_tank_sprite()
        
        # Swarm Monster - Small, insect-like
        self.sprites['swarm'] = self._create_swarm_sprite()
        
        # Stealth Monster - Shadowy, semi-transparent
        self.sprites['stealth'] = self._create_stealth_sprite()
        
        # Flying Monster - Winged creature
        self.sprites['flying'] = self._create_flying_sprite()
        
        # Basic Monster - Default fallback
        self.sprites['basic'] = self._create_basic_sprite()
    
    def _create_speed_sprite(self):
        """Create a sleek, fast-looking monster sprite"""
        size = 32
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Main body - streamlined teardrop shape
        body_points = [
            (center_x - size // 2, center_y),
            (center_x + size // 2, center_y - size // 4),
            (center_x + size // 2, center_y + size // 4),
        ]
        pygame.draw.polygon(surface, YELLOW, body_points)
        pygame.draw.polygon(surface, (220, 220, 0), body_points, 2)
        
        # Streamlined head
        pygame.draw.circle(surface, YELLOW, (center_x - size // 3, center_y), size // 3)
        pygame.draw.circle(surface, (220, 220, 0), (center_x - size // 3, center_y), size // 3, 2)
        
        # Motion streaks behind
        for i in range(4):
            offset = i * 2
            pygame.draw.line(surface, (255, 255, 150, 150), 
                           (center_x + size // 2, center_y - size // 4 + offset),
                           (center_x + size // 2 + 5, center_y - size // 4 + offset), 2)
        
        # Bright eye
        pygame.draw.circle(surface, WHITE, (center_x - size // 4, center_y), 4)
        pygame.draw.circle(surface, BLACK, (center_x - size // 4, center_y), 2)
        
        return surface
    
    def _create_tank_sprite(self):
        """Create a large, armored tank monster sprite"""
        size = 40
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Main body - large armored rectangle
        body_rect = pygame.Rect(center_x - size * 2 // 3, center_y - size // 2, 
                               size * 4 // 3, size)
        pygame.draw.rect(surface, (100, 100, 100), body_rect, border_radius=6)
        pygame.draw.rect(surface, DARK_GRAY, body_rect, 3, border_radius=6)
        
        # Armor plates (horizontal)
        for i in range(4):
            plate_y = center_y - size // 2 + 5 + i * 6
            plate_rect = pygame.Rect(center_x - size * 2 // 3 + 4, plate_y, 
                                    size * 4 // 3 - 8, 4)
            pygame.draw.rect(surface, (80, 80, 80), plate_rect)
        
        # Armor rivets
        for i in range(2):
            for j in range(3):
                rivet_x = center_x - size * 2 // 3 + 8 + j * (size * 4 // 3 - 16) // 2
                rivet_y = center_y - size // 2 + 8 + i * (size - 16)
                pygame.draw.circle(surface, DARK_GRAY, (rivet_x, rivet_y), 2)
        
        # Glowing red eye
        pygame.draw.circle(surface, RED, (center_x + size // 3, center_y), 5)
        pygame.draw.circle(surface, (255, 150, 150), (center_x + size // 3, center_y), 3)
        pygame.draw.circle(surface, WHITE, (center_x + size // 3 + 1, center_y - 1), 1)
        
        return surface
    
    def _create_swarm_sprite(self):
        """Create a small, insect-like swarm monster sprite"""
        size = 24
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Small segmented body
        pygame.draw.ellipse(surface, GREEN, 
                          (center_x - size // 2, center_y - size // 3, size, size * 2 // 3))
        pygame.draw.ellipse(surface, (0, 200, 0), 
                          (center_x - size // 2, center_y - size // 3, size, size * 2 // 3), 2)
        
        # Body segments
        for i in range(2):
            seg_x = center_x - size // 4 + i * size // 2
            pygame.draw.line(surface, (0, 150, 0), 
                           (seg_x, center_y - size // 3), 
                           (seg_x, center_y + size // 3), 1)
        
        # Transparent wings (up position)
        wing_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        wing_surface.set_alpha(180)
        wing_color = (100, 255, 100)
        pygame.draw.ellipse(wing_surface, wing_color, 
                          (center_x - size // 2, center_y - size // 2, size // 2, size))
        pygame.draw.ellipse(wing_surface, wing_color, 
                          (center_x, center_y - size // 2, size // 2, size))
        surface.blit(wing_surface, (0, 0))
        
        # Wing veins
        pygame.draw.line(surface, (0, 200, 0), 
                        (center_x - size // 4, center_y - size // 2),
                        (center_x - size // 4, center_y), 1)
        pygame.draw.line(surface, (0, 200, 0), 
                        (center_x + size // 4, center_y - size // 2),
                        (center_x + size // 4, center_y), 1)
        
        # Antennae
        pygame.draw.line(surface, BLACK, (center_x, center_y - size // 3), 
                        (center_x - 2, center_y - size // 2), 2)
        pygame.draw.line(surface, BLACK, (center_x, center_y - size // 3), 
                        (center_x + 2, center_y - size // 2), 2)
        pygame.draw.circle(surface, BLACK, (center_x - 2, center_y - size // 2), 1)
        pygame.draw.circle(surface, BLACK, (center_x + 2, center_y - size // 2), 1)
        
        # Compound eyes
        pygame.draw.circle(surface, BLACK, (center_x - 2, center_y - size // 4), 2)
        pygame.draw.circle(surface, BLACK, (center_x + 2, center_y - size // 4), 2)
        
        return surface
    
    def _create_stealth_sprite(self):
        """Create a shadowy, stealth monster sprite"""
        size = 32
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Outer glow effect
        glow_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        for radius in range(size, size + 8, 2):
            alpha = max(0, 80 - (radius - size) * 10)
            temp_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            temp_surface.set_alpha(alpha)
            pygame.draw.circle(temp_surface, PURPLE, (center_x, center_y), radius)
            glow_surface.blit(temp_surface, (0, 0))
        surface.blit(glow_surface, (0, 0))
        
        # Semi-transparent body - shadowy form
        body_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        body_surface.set_alpha(160)
        pygame.draw.ellipse(body_surface, PURPLE, 
                          (center_x - size // 2, center_y - size // 3, size, size * 2 // 3))
        surface.blit(body_surface, (0, 0))
        
        # Wispy edges
        edge_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        edge_surface.set_alpha(100)
        for i in range(8):
            angle = (i / 8) * math.pi * 2
            x1 = center_x + math.cos(angle) * (size // 2 - 2)
            y1 = center_y + math.sin(angle) * (size // 3)
            x2 = center_x + math.cos(angle) * (size // 2 + 2)
            y2 = center_y + math.sin(angle) * (size // 3)
            pygame.draw.line(edge_surface, PURPLE, (x1, y1), (x2, y2), 1)
        surface.blit(edge_surface, (0, 0))
        
        # Glowing eyes - only visible feature (fully opaque)
        eye_color = (200, 100, 255)
        pygame.draw.circle(surface, eye_color, (center_x - 4, center_y - 2), 3)
        pygame.draw.circle(surface, eye_color, (center_x + 4, center_y - 2), 3)
        pygame.draw.circle(surface, WHITE, (center_x - 4, center_y - 2), 1)
        pygame.draw.circle(surface, WHITE, (center_x + 4, center_y - 2), 1)
        
        return surface
    
    def _create_flying_sprite(self):
        """Create a winged flying monster sprite"""
        size = 32
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Body - streamlined
        body_rect = pygame.Rect(center_x - size // 3, center_y - size // 4, 
                              size * 2 // 3, size // 2)
        pygame.draw.ellipse(surface, BLUE, body_rect)
        pygame.draw.ellipse(surface, (0, 80, 200), body_rect, 2)
        
        # Body details
        pygame.draw.line(surface, (0, 80, 200), 
                        (center_x - size // 3, center_y), 
                        (center_x + size // 3, center_y), 1)
        
        # Large wings (up position) - bat-like
        left_wing_points = [
            (center_x - size // 2, center_y),
            (center_x - size // 2, center_y - size // 2),
            (center_x - size // 4, center_y - size * 3 // 4),
            (center_x, center_y - size // 2),
            (center_x, center_y)
        ]
        right_wing_points = [
            (center_x, center_y),
            (center_x, center_y - size // 2),
            (center_x + size // 4, center_y - size * 3 // 4),
            (center_x + size // 2, center_y - size // 2),
            (center_x + size // 2, center_y)
        ]
        
        pygame.draw.polygon(surface, (100, 150, 255), left_wing_points)
        pygame.draw.polygon(surface, (100, 150, 255), right_wing_points)
        pygame.draw.polygon(surface, (0, 80, 200), left_wing_points, 2)
        pygame.draw.polygon(surface, (0, 80, 200), right_wing_points, 2)
        
        # Wing membrane details
        pygame.draw.line(surface, (0, 80, 200), 
                        (center_x - size // 4, center_y - size * 3 // 4),
                        (center_x - size // 2, center_y - size // 2), 1)
        pygame.draw.line(surface, (0, 80, 200), 
                        (center_x + size // 4, center_y - size * 3 // 4),
                        (center_x + size // 2, center_y - size // 2), 1)
        
        # Head
        pygame.draw.circle(surface, BLUE, (center_x, center_y - size // 4), size // 6)
        pygame.draw.circle(surface, (0, 80, 200), (center_x, center_y - size // 4), size // 6, 1)
        
        # Eye
        pygame.draw.circle(surface, WHITE, (center_x, center_y - size // 4), 3)
        pygame.draw.circle(surface, BLACK, (center_x, center_y - size // 4), 2)
        
        return surface
    
    def _create_basic_sprite(self):
        """Create a basic monster sprite"""
        size = 30
        surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        center_x, center_y = size, size
        
        # Body - rounded blob
        pygame.draw.ellipse(surface, RED, 
                          (center_x - size // 2, center_y - size // 3, size, size * 2 // 3))
        pygame.draw.ellipse(surface, (200, 0, 0), 
                          (center_x - size // 2, center_y - size // 3, size, size * 2 // 3), 2)
        
        # Simple features
        # Eyes
        pygame.draw.circle(surface, WHITE, (center_x - 4, center_y - 2), 3)
        pygame.draw.circle(surface, WHITE, (center_x + 4, center_y - 2), 3)
        pygame.draw.circle(surface, BLACK, (center_x - 4, center_y - 2), 2)
        pygame.draw.circle(surface, BLACK, (center_x + 4, center_y - 2), 2)
        
        # Mouth
        pygame.draw.arc(surface, BLACK, 
                       (center_x - 4, center_y, 8, 6), 0, math.pi, 2)
        
        return surface
    
    def get_monster_sprite(self, monster_type):
        """Get sprite for a monster type"""
        return self.sprites.get(monster_type, self.sprites['basic'])
    
    def get_rotated_sprite(self, sprite, angle):
        """Get a rotated version of a sprite"""
        return pygame.transform.rotate(sprite, -math.degrees(angle))

# Global asset manager instance
_asset_manager = None

def get_asset_manager():
    """Get the global asset manager instance"""
    global _asset_manager
    if _asset_manager is None:
        _asset_manager = AssetManager()
    return _asset_manager

