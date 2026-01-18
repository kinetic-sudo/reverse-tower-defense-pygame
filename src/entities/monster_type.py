"""Specific monster type implementations"""

from src.entities.monster import Monster
from config import *

class SpeedMonster(Monster):
    """Fast but fragile monster"""
    
    @staticmethod
    def default_genes():
        return {
            'hp': 60,
            'speed': 4.0,
            'armor': 0,
            'size': 15,
            'color': YELLOW,
            'ability': 'dash'
        }

class TankMonster(Monster):
    """Slow but heavily armored"""
    
    @staticmethod
    def default_genes():
        return {
            'hp': 200,
            'speed': 1.0,
            'armor': 5,
            'size': 30,
            'color': GRAY,
            'ability': 'shield'
        }

class SwarmMonster(Monster):
    """Cheap units meant to overwhelm"""
    
    @staticmethod
    def default_genes():
        return {
            'hp': 40,
            'speed': 2.5,
            'armor': 0,
            'size': 12,
            'color': GREEN,
            'ability': 'multiply'
        }

class StealthMonster(Monster):
    """Harder to target"""
    
    @staticmethod
    def default_genes():
        return {
            'hp': 80,
            'speed': 3.0,
            'armor': 2,
            'size': 18,
            'color': PURPLE,
            'ability': 'cloak'
        }

class FlyingMonster(Monster):
    """Can take alternative paths"""
    
    @staticmethod
    def default_genes():
        return {
            'hp': 70,
            'speed': 3.5,
            'armor': 0,
            'size': 16,
            'color': BLUE,
            'ability': 'fly'
        }

# Monster type registry
MONSTER_TYPES = {
    'speed': SpeedMonster,
    'tank': TankMonster,
    'swarm': SwarmMonster,
    'stealth': StealthMonster,
    'flying': FlyingMonster
}

def create_monster(monster_type, x, y, genes=None):
    """Factory function to create monsters"""
    if monster_type in MONSTER_TYPES:
        return MONSTER_TYPES[monster_type](x, y, genes)
    return Monster(x, y, genes)