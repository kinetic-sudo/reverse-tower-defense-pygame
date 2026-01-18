"""Genetic algorithm utilities for evolution"""

import random
import numpy as np

class GeneticAlgorithm:
    """Helper class for genetic algorithm operations"""
    
    @staticmethod
    def tournament_selection(population, tournament_size=3):
        """Select individual using tournament selection"""
        tournament = random.sample(population, min(tournament_size, len(population)))
        return max(tournament, key=lambda x: x.get('fitness', 0))
    
    @staticmethod
    def roulette_selection(population):
        """Select individual using fitness-proportionate selection"""
        total_fitness = sum(ind.get('fitness', 0) for ind in population)
        if total_fitness == 0:
            return random.choice(population)
        
        pick = random.uniform(0, total_fitness)
        current = 0
        for individual in population:
            current += individual.get('fitness', 0)
            if current > pick:
                return individual
        
        return population[-1]
    
    @staticmethod
    def uniform_crossover(genes1, genes2):
        """Uniform crossover between two gene sets"""
        child = {}
        for key in genes1.keys():
            if random.random() < 0.5:
                child[key] = genes1[key]
            else:
                child[key] = genes2[key]
        return child
    
    @staticmethod
    def blend_crossover(genes1, genes2, alpha=0.5):
        """Blend numerical genes"""
        child = {}
        for key in genes1.keys():
            if isinstance(genes1[key], (int, float)):
                # Blend numerical values
                val1, val2 = genes1[key], genes2[key]
                child[key] = val1 + alpha * (val2 - val1)
            else:
                # Random choice for non-numerical
                child[key] = random.choice([genes1[key], genes2[key]])
        return child
    
    @staticmethod
    def gaussian_mutation(value, mutation_strength=0.1):
        """Apply Gaussian mutation to a numerical value"""
        return value * (1 + np.random.normal(0, mutation_strength))
    
    @staticmethod
    def calculate_diversity(population):
        """Calculate genetic diversity in population"""
        if len(population) < 2:
            return 0.0
        
        # Simple diversity measure based on gene variance
        gene_values = {}
        for ind in population:
            for key, value in ind.get('genes', {}).items():
                if isinstance(value, (int, float)):
                    if key not in gene_values:
                        gene_values[key] = []
                    gene_values[key].append(value)
        
        if not gene_values:
            return 0.0
        
        # Average coefficient of variation
        diversities = []
        for values in gene_values.values():
            if len(values) > 1:
                mean = np.mean(values)
                if mean != 0:
                    cv = np.std(values) / mean
                    diversities.append(cv)
        
        return np.mean(diversities) if diversities else 0.0