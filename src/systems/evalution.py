"""Genetic algorithm evolution system"""

import random
import copy
from config import *

class EvolutionSystem:
    """Manages monster evolution through genetic algorithms"""
    
    def __init__(self, game):
        self.game = game
        self.population = []
        self.generation = 0
        self.successful_monsters = []
        self.mutation_rate = MUTATION_RATE
        self.crossover_rate = CROSSOVER_RATE
        
        # Initialize random population
        self.initialize_population()
    
    def initialize_population(self):
        """Create initial random population"""
        from src.entities.monster import Monster
        
        for _ in range(POPULATION_SIZE):
            genes = self.random_genes()
            self.population.append({
                'genes': genes,
                'fitness': 0
            })
    
    def random_genes(self):
        """Generate random genes"""
        return {
            'hp': random.randint(50, 150),
            'speed': random.uniform(1.0, 4.0),
            'armor': random.randint(0, 5),
            'size': random.randint(12, 30),
            'color': (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)),
            'ability': random.choice([None, 'dash', 'shield', 'cloak'])
        }
    
    def record_success(self, monster):
        """Record a successful monster"""
        self.successful_monsters.append({
            'genes': monster.get_genes(),
            'fitness': monster.fitness
        })
    
    def evolve_population(self):
        """Evolve the population based on fitness"""
        if not self.successful_monsters:
            return
        
        # Sort by fitness
        self.successful_monsters.sort(key=lambda x: x['fitness'], reverse=True)
        
        # Keep elite
        new_population = self.successful_monsters[:ELITE_SIZE]
        
        # Generate rest through crossover and mutation
        while len(new_population) < POPULATION_SIZE:
            if random.random() < self.crossover_rate and len(self.successful_monsters) >= 2:
                # Crossover
                parent1 = self.select_parent()
                parent2 = self.select_parent()
                child = self.crossover(parent1['genes'], parent2['genes'])
            else:
                # Clone
                parent = self.select_parent()
                child = copy.deepcopy(parent['genes'])
            
            # Mutate
            if random.random() < self.mutation_rate:
                child = self.mutate(child)
            
            new_population.append({'genes': child, 'fitness': 0})
        
        self.population = new_population
        self.generation += 1
        self.successful_monsters = []
    
    def select_parent(self):
        """Tournament selection"""
        tournament_size = 3
        tournament = random.sample(self.successful_monsters, min(tournament_size, len(self.successful_monsters)))
        return max(tournament, key=lambda x: x['fitness'])
    
    def crossover(self, genes1, genes2):
        """Single-point crossover"""
        child = {}
        gene_keys = list(genes1.keys())
        crossover_point = random.randint(0, len(gene_keys))
        
        for i, key in enumerate(gene_keys):
            if i < crossover_point:
                child[key] = copy.deepcopy(genes1[key])
            else:
                child[key] = copy.deepcopy(genes2[key])
        
        return child
    
    def mutate(self, genes):
        """Mutate genes randomly"""
        mutated = copy.deepcopy(genes)
        
        mutation_type = random.choice(['hp', 'speed', 'armor', 'size'])
        
        if mutation_type == 'hp':
            mutated['hp'] = max(20, min(300, mutated['hp'] + random.randint(-20, 20)))
        elif mutation_type == 'speed':
            mutated['speed'] = max(0.5, min(6.0, mutated['speed'] + random.uniform(-0.5, 0.5)))
        elif mutation_type == 'armor':
            mutated['armor'] = max(0, min(10, mutated['armor'] + random.randint(-1, 1)))
        elif mutation_type == 'size':
            mutated['size'] = max(10, min(40, mutated['size'] + random.randint(-3, 3)))
        
        return mutated
    
    def get_evolved_population(self):
        """Get current population for spawning"""
        return self.population
    
    def get_best_genes(self):
        """Get the best performing genes"""
        if self.population:
            best = max(self.population, key=lambda x: x['fitness'])
            return best['genes']
        return None