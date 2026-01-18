"""Heads-up display for game info"""

import pygame
from config import *

class HUD:
    """Displays game information"""
    
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 20)
    
    def render(self, screen):
        """Render HUD elements"""
        # DNA counter
        dna_text = self.font_large.render(f"DNA: {self.game.dna}", True, GREEN)
        screen.blit(dna_text, (10, 10))
        
        # Wave number
        wave_text = self.font_medium.render(f"Wave: {self.game.wave_number}", True, WHITE)
        screen.blit(wave_text, (10, 50))
        
        # Generation
        gen_text = self.font_medium.render(f"Generation: {self.game.evolution_system.generation}", True, PURPLE)
        screen.blit(gen_text, (10, 80))
        
        # Monsters alive
        monster_count = len(self.game.monsters)
        monster_text = self.font_medium.render(f"Monsters: {monster_count}", True, RED)
        screen.blit(monster_text, (10, 110))
        
        # Goal infection
        if self.game.goal_infection > 0:
            infection_text = self.font_medium.render(f"Infection: {self.game.goal_infection}%", True, BLUE)
            screen.blit(infection_text, (10, 140))
        
        # Instructions
        instructions = [
            "SPACE - Start Wave",
            "G - Gene Lab",
            "ESC - Pause"
        ]
        
        y_offset = SCREEN_HEIGHT - 100
        for instruction in instructions:
            text = self.font_small.render(instruction, True, GRAY)
            screen.blit(text, (10, y_offset))
            y_offset += 25