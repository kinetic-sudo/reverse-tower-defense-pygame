"""A* pathfinding implementation"""

import heapq
import math
from config import *

class PathFinder:
    """A* pathfinding for monsters"""
    
    def __init__(self, grid):
        self.grid = grid
        self.width = len(grid[0]) if grid else 0
        self.height = len(grid) if grid else 0
    
    def find_path(self, start, goal):
        """Find shortest path from start to goal using A*"""
        if not self.is_valid(start) or not self.is_valid(goal):
            return []
        
        # Initialize
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        
        while open_set:
            current = heapq.heappop(open_set)[1]
            
            if current == goal:
                return self.reconstruct_path(came_from, current)
            
            for neighbor in self.get_neighbors(current):
                tentative_g = g_score[current] + 1
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + self.heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
        
        return []  # No path found
    
    def heuristic(self, a, b):
        """Manhattan distance heuristic"""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def get_neighbors(self, pos):
        """Get valid neighboring cells"""
        x, y = pos
        neighbors = []
        
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if self.is_valid((nx, ny)) and self.is_walkable((nx, ny)):
                neighbors.append((nx, ny))
        
        return neighbors
    
    def is_valid(self, pos):
        """Check if position is within grid bounds"""
        x, y = pos
        return 0 <= x < self.width and 0 <= y < self.height
    
    def is_walkable(self, pos):
        """Check if cell is walkable"""
        x, y = pos
        return self.grid[y][x] != 1  # 1 = obstacle
    
    def reconstruct_path(self, came_from, current):
        """Reconstruct path from came_from dictionary"""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path