"""Terrain types and properties"""

class TerrainType:
    """Different terrain types with properties"""
    
    EMPTY = 0
    OBSTACLE = 1
    SLOW = 2
    FAST = 3
    DAMAGE = 4
    
    @staticmethod
    def get_speed_multiplier(terrain_type):
        """Get movement speed multiplier for terrain"""
        multipliers = {
            TerrainType.EMPTY: 1.0,
            TerrainType.OBSTACLE: 0.0,
            TerrainType.SLOW: 0.5,
            TerrainType.FAST: 1.5,
            TerrainType.DAMAGE: 1.0
        }
        return multipliers.get(terrain_type, 1.0)
    
    @staticmethod
    def is_walkable(terrain_type):
        """Check if terrain is walkable"""
        return terrain_type != TerrainType.OBSTACLE
    
    @staticmethod
    def get_damage(terrain_type):
        """Get damage dealt by terrain per second"""
        if terrain_type == TerrainType.DAMAGE:
            return 5
        return 0

class Terrain:
    """Represents a terrain cell"""
    
    def __init__(self, terrain_type=TerrainType.EMPTY):
        self.terrain_type = terrain_type
        self.speed_multiplier = TerrainType.get_speed_multiplier(terrain_type)
        self.walkable = TerrainType.is_walkable(terrain_type)
        self.damage = TerrainType.get_damage(terrain_type)