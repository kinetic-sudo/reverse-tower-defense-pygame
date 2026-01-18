"""Level loading and management"""

import pygame
import math
from config import *
from src.entities.tower import Tower
from src.systems.pathfinding import PathFinder
from src.util.glow_effects import draw_glow_line, draw_glow_rect

class Level:
    """Manages level data and rendering"""
    
    def __init__(self):
        self.grid = None
        self.spawn_point = None
        self.goal_point = None
        self.path = None
        self.pathfinder = None
        self.towers = []
        self.path_animation_time = 0.0
    
    def load_level(self, level_num):
        """Load a specific level"""
        if level_num == 1:
            self.load_level_1()
        else:
            self.load_default_level()
        
        # Calculate path
        if self.spawn_point and self.goal_point:
            self.pathfinder = PathFinder(self.grid)
            self.path = self.pathfinder.find_path(self.spawn_point, self.goal_point)
    
    def load_default_level(self):
        """Load a default test level"""
        # Create grid (0 = walkable, 1 = obstacle)
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        
        # Set spawn and goal
        self.spawn_point = (0, GRID_HEIGHT // 2)
        self.goal_point = (GRID_WIDTH - 1, GRID_HEIGHT // 2)
    
    def load_level_1(self):
        """Load level 1 with towers"""
        # Create grid
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        
        # Set spawn and goal
        self.spawn_point = (1, GRID_HEIGHT // 2)
        self.goal_point = (GRID_WIDTH - 2, GRID_HEIGHT // 2)
        
        # Add some obstacles
        for i in range(5, 15):
            if i != GRID_HEIGHT // 2:
                self.grid[i][GRID_WIDTH // 3] = 1
        
        # Add towers
        self.towers = [
            Tower(GRID_WIDTH // 3 + 2, GRID_HEIGHT // 2 - 3),
            Tower(GRID_WIDTH // 3 + 2, GRID_HEIGHT // 2 + 3),
            Tower(GRID_WIDTH // 2, GRID_HEIGHT // 2 - 2),
            Tower(GRID_WIDTH // 2, GRID_HEIGHT // 2 + 2),
            Tower(GRID_WIDTH * 2 // 3, GRID_HEIGHT // 2)
        ]
    
    def get_path(self):
        """Get the current path"""
        return self.path
    
    def update(self, dt):
        """Update level animations"""
        self.path_animation_time += dt
    
    def render(self, screen):
        """Render the level with modern graphics"""
        # Draw dark futuristic background
        screen.fill(DARK_BG)
        
        # Draw grid with subtle pattern
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                
                if self.grid[y][x] == 1:
                    # Obstacle - dark metallic with subtle glow
                    pygame.draw.rect(screen, (40, 40, 50), rect)
                    pygame.draw.rect(screen, (60, 60, 70), rect, 2)
                else:
                    # Walkable - very dark with subtle grid
                    pygame.draw.rect(screen, (15, 15, 20), rect)
                    # Subtle grid lines
                    if (x + y) % 2 == 0:
                        pygame.draw.rect(screen, (25, 25, 30), rect)
                
                # Very subtle grid lines
                pygame.draw.rect(screen, (30, 30, 40), rect, 1)
        
        # Draw glowing path
        if self.path:
            for i in range(len(self.path) - 1):
                start = (
                    self.path[i][0] * GRID_SIZE + GRID_SIZE // 2,
                    self.path[i][1] * GRID_SIZE + GRID_SIZE // 2
                )
                end = (
                    self.path[i+1][0] * GRID_SIZE + GRID_SIZE // 2,
                    self.path[i+1][1] * GRID_SIZE + GRID_SIZE // 2
                )
                
                # Animated glow effect
                glow_intensity = int(150 + 50 * math.sin(self.path_animation_time * 3 + i))
                path_color = (255, 100 + glow_intensity // 3, 0)
                
                # Draw glow line
                draw_glow_line(screen, start, end, path_color, width=4, glow_width=8)
                # Draw main path line
                pygame.draw.line(screen, PATH_COLOR, start, end, 4)
        
        # Draw spawn point with glow
        if self.spawn_point:
            spawn_x = self.spawn_point[0] * GRID_SIZE + GRID_SIZE // 2
            spawn_y = self.spawn_point[1] * GRID_SIZE + GRID_SIZE // 2
            
            # Glow effect
            glow_radius = 25 + 5 * math.sin(self.path_animation_time * 4)
            glow_surface = pygame.Surface((GRID_SIZE * 2, GRID_SIZE * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*START_COLOR, 100), 
                             (GRID_SIZE, GRID_SIZE), int(glow_radius))
            screen.blit(glow_surface, (spawn_x - GRID_SIZE, spawn_y - GRID_SIZE))
            
            # Main spawn circle
            pygame.draw.circle(screen, START_COLOR, (spawn_x, spawn_y), GRID_SIZE // 2)
            pygame.draw.circle(screen, BRIGHT_WHITE, (spawn_x, spawn_y), GRID_SIZE // 2, 3)
            # Inner glow
            pygame.draw.circle(screen, NEON_GREEN, (spawn_x, spawn_y), GRID_SIZE // 4)
        
        # Draw goal point with glow
        if self.goal_point:
            goal_x = self.goal_point[0] * GRID_SIZE + GRID_SIZE // 2
            goal_y = self.goal_point[1] * GRID_SIZE + GRID_SIZE // 2
            
            # Pulsing glow effect
            glow_radius = 30 + 8 * math.sin(self.path_animation_time * 5)
            glow_surface = pygame.Surface((GRID_SIZE * 2, GRID_SIZE * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*GOAL_COLOR, 120), 
                             (GRID_SIZE, GRID_SIZE), int(glow_radius))
            screen.blit(glow_surface, (goal_x - GRID_SIZE, goal_y - GRID_SIZE))
            
            # Main goal circle
            pygame.draw.circle(screen, GOAL_COLOR, (goal_x, goal_y), GRID_SIZE // 2)
            pygame.draw.circle(screen, BRIGHT_WHITE, (goal_x, goal_y), GRID_SIZE // 2, 3)
            # Inner pulsing core
            core_size = int(GRID_SIZE // 3 + 3 * math.sin(self.path_animation_time * 6))
            pygame.draw.circle(screen, NEON_CYAN, (goal_x, goal_y), core_size)