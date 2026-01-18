"""Level loading and management"""

import pygame
from config import *
from src.entities.tower import Tower
from src.systems.pathfinding import PathFinder

class Level:
    """Manages level data and rendering"""
    
    def __init__(self):
        self.grid = None
        self.spawn_point = None
        self.goal_point = None
        self.path = None
        self.pathfinder = None
        self.towers = []
    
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
    
    def render(self, screen):
        """Render the level"""
        # Draw grid
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                
                if self.grid[y][x] == 1:
                    # Obstacle
                    pygame.draw.rect(screen, GRAY, rect)
                else:
                    # Walkable
                    pygame.draw.rect(screen, BLACK, rect)
                
                # Grid lines
                pygame.draw.rect(screen, DARK_GRAY, rect, 1)
        
        # Draw spawn point
        if self.spawn_point:
            spawn_rect = pygame.Rect(
                self.spawn_point[0] * GRID_SIZE,
                self.spawn_point[1] * GRID_SIZE,
                GRID_SIZE, GRID_SIZE
            )
            pygame.draw.rect(screen, START_COLOR, spawn_rect)
        
        # Draw goal point
        if self.goal_point:
            goal_rect = pygame.Rect(
                self.goal_point[0] * GRID_SIZE,
                self.goal_point[1] * GRID_SIZE,
                GRID_SIZE, GRID_SIZE
            )
            pygame.draw.rect(screen, GOAL_COLOR, goal_rect)
        
        # Draw path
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
                pygame.draw.line(screen, PATH_COLOR, start, end, 3)