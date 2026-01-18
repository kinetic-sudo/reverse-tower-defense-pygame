"""Physics and collision detection utilities"""

import math

class Physics:
    """Physics utilities for game objects"""
    
    @staticmethod
    def distance(x1, y1, x2, y2):
        """Calculate distance between two points"""
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    
    @staticmethod
    def circle_collision(x1, y1, r1, x2, y2, r2):
        """Check collision between two circles"""
        dist = Physics.distance(x1, y1, x2, y2)
        return dist < (r1 + r2)
    
    @staticmethod
    def point_in_rect(px, py, rx, ry, rw, rh):
        """Check if point is in rectangle"""
        return rx <= px <= rx + rw and ry <= py <= ry + rh
    
    @staticmethod
    def normalize_vector(x, y):
        """Normalize a vector"""
        length = math.sqrt(x * x + y * y)
        if length == 0:
            return 0, 0
        return x / length, y / length
    
    @staticmethod
    def angle_between(x1, y1, x2, y2):
        """Calculate angle between two points"""
        return math.atan2(y2 - y1, x2 - x1)
    
    @staticmethod
    def rotate_point(x, y, cx, cy, angle):
        """Rotate point around center"""
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        
        dx = x - cx
        dy = y - cy
        
        new_x = cx + dx * cos_a - dy * sin_a
        new_y = cy + dx * sin_a + dy * cos_a
        
        return new_x, new_y