"""Save and load game state"""

import json
import pickle
import os

class GameSerializer:
    """Handles saving and loading game state"""
    
    @staticmethod
    def save_game(game, filename="savegame.json"):
        """Save current game state"""
        state = {
            'dna': game.dna,
            'wave_number': game.wave_number,
            'goal_infection': game.goal_infection,
            'generation': game.evolution_system.generation,
            'population': game.evolution_system.population
        }
        
        try:
            with open(filename, 'w') as f:
                json.dump(state, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving game: {e}")
            return False
    
    @staticmethod
    def load_game(game, filename="savegame.json"):
        """Load saved game state"""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(filename, 'r') as f:
                state = json.load(f)
            
            game.dna = state.get('dna', 100)
            game.wave_number = state.get('wave_number', 0)
            game.goal_infection = state.get('goal_infection', 0)
            game.evolution_system.generation = state.get('generation', 0)
            game.evolution_system.population = state.get('population', [])
            
            return True
        except Exception as e:
            print(f"Error loading game: {e}")
            return False
    
    @staticmethod
    def save_evolution_data(evolution_system, filename="evolution.pkl"):
        """Save evolution data with pickle for complex objects"""
        data = {
            'population': evolution_system.population,
            'generation': evolution_system.generation,
            'successful_monsters': evolution_system.successful_monsters
        }
        
        try:
            with open(filename, 'wb') as f:
                pickle.dump(data, f)
            return True
        except Exception as e:
            print(f"Error saving evolution data: {e}")
            return False
    
    @staticmethod
    def load_evolution_data(evolution_system, filename="evolution.pkl"):
        """Load evolution data"""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(filename, 'rb') as f:
                data = pickle.load(f)
            
            evolution_system.population = data.get('population', [])
            evolution_system.generation = data.get('generation', 0)
            evolution_system.successful_monsters = data.get('successful_monsters', [])
            
            return True
        except Exception as e:
            print(f"Error loading evolution data: {e}")
            return False