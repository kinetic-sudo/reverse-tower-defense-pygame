"""AI strategy selection and adaptation"""

import numpy as np
from src.ai.neutral_network import NeuralNetwork

class StrategySelector:
    """Selects and adapts strategies using neural network"""
    
    def __init__(self, game):
        self.game = game
        
        # Tower targeting strategies
        self.strategies = ['closest', 'weakest', 'strongest', 'fastest']
        
        # Neural network for strategy selection
        # Input: [monster_hp_avg, monster_speed_avg, wave_num, towers_remaining]
        # Output: strategy probabilities
        self.nn = NeuralNetwork(input_size=4, output_size=len(self.strategies))
        
        self.strategy_history = []
        self.performance_history = []
    
    def get_game_state(self):
        """Extract features from current game state"""
        monsters = self.game.monsters
        
        if not monsters:
            return np.array([[50, 2.0, self.game.wave_number, len(self.game.towers)]])
        
        avg_hp = np.mean([m.hp for m in monsters])
        avg_speed = np.mean([m.speed for m in monsters])
        wave_num = self.game.wave_number
        tower_count = len(self.game.towers)
        
        return np.array([[avg_hp, avg_speed, wave_num, tower_count]])
    
    def select_strategy(self):
        """Select best strategy based on current state"""
        state = self.get_game_state()
        probabilities = self.nn.predict(state)[0]
        
        # Epsilon-greedy selection
        epsilon = 0.1
        if np.random.random() < epsilon:
            # Explore
            strategy_idx = np.random.randint(len(self.strategies))
        else:
            # Exploit
            strategy_idx = np.argmax(probabilities)
        
        strategy = self.strategies[strategy_idx]
        self.strategy_history.append((state, strategy_idx))
        
        return strategy
    
    def update_tower_strategies(self):
        """Update all tower targeting strategies"""
        strategy = self.select_strategy()
        for tower in self.game.towers:
            tower.targeting_priority = strategy
    
    def record_performance(self, monsters_killed, monsters_escaped):
        """Record performance for learning"""
        # Simple reward: kills - escapes
        reward = monsters_killed - monsters_escaped * 2
        self.performance_history.append(reward)
    
    def learn(self):
        """Update neural network based on performance"""
        if len(self.strategy_history) < 5:
            return
        
        # Use recent performance to update network
        recent_reward = np.mean(self.performance_history[-5:])
        
        for state, strategy_idx in self.strategy_history[-5:]:
            # Create target with reward signal
            target = np.zeros((1, len(self.strategies)))
            target[0, strategy_idx] = 1.0 if recent_reward > 0 else 0.0
            
            self.nn.train(state, target)
        
        # Clear old history
        if len(self.strategy_history) > 20:
            self.strategy_history = self.strategy_history[-10:]
            self.performance_history = self.performance_history[-10:]