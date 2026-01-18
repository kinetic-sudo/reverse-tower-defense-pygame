"""Heads-up display for game info"""

import pygame
import math
from config import *
from src.util.glow_effects import draw_glow_rect

class HUD:
    """Displays game information"""
    
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 40)
        self.font_medium = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 20)
        self.pulse_time = 0.0
    
    def render(self, screen):
        """Render HUD elements with modern design"""
        self.pulse_time += 0.05
        
        # HUD Panel background
        hud_rect = pygame.Rect(8, 8, 280, 180)
        hud_surface = pygame.Surface((hud_rect.width, hud_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(hud_surface, (*UI_BG[:3], 220), 
                       (0, 0, hud_rect.width, hud_rect.height), border_radius=8)
        screen.blit(hud_surface, (hud_rect.x, hud_rect.y))
        
        # Glowing border
        draw_glow_rect(screen, hud_rect, UI_BORDER, glow_size=2)
        pygame.draw.rect(screen, UI_BORDER, hud_rect, 2, border_radius=8)
        
        y_pos = 20
        
        # DNA counter with glow
        pulse = int(200 + 55 * math.sin(self.pulse_time))
        dna_color = (0, pulse, 100)
        dna_text = self.font_large.render(f"DNA: {self.game.dna}", True, dna_color)
        dna_glow = self.font_large.render(f"DNA: {self.game.dna}", True, (*dna_color, 100))
        screen.blit(dna_glow, (13, y_pos + 1))
        screen.blit(dna_text, (12, y_pos))
        y_pos += 40
        
        # Wave number
        wave_text = self.font_medium.render(f"Wave: {self.game.wave_number}", True, BRIGHT_WHITE)
        screen.blit(wave_text, (12, y_pos))
        y_pos += 30
        
        # Generation with glow
        gen_pulse = int(200 + 55 * math.sin(self.pulse_time * 1.5))
        gen_color = (gen_pulse, 100, 255)
        gen_text = self.font_medium.render(f"Gen: {self.game.evolution_system.generation}", True, gen_color)
        screen.blit(gen_text, (12, y_pos))
        y_pos += 30
        
        # Monsters alive
        monster_count = len(self.game.monsters)
        monster_text = self.font_medium.render(f"Active: {monster_count}", True, NEON_RED)
        screen.blit(monster_text, (12, y_pos))
        y_pos += 30
        
        # Goal infection
        if self.game.goal_infection > 0:
            infection_text = self.font_medium.render(f"Infection: {self.game.goal_infection}%", True, NEON_BLUE)
            screen.blit(infection_text, (12, y_pos))
        
        # Instructions panel at bottom
        instructions_rect = pygame.Rect(8, SCREEN_HEIGHT - 110, 200, 102)
        inst_surface = pygame.Surface((instructions_rect.width, instructions_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(inst_surface, (*UI_BG[:3], 180), 
                       (0, 0, instructions_rect.width, instructions_rect.height), border_radius=6)
        screen.blit(inst_surface, (instructions_rect.x, instructions_rect.y))
        pygame.draw.rect(screen, UI_BORDER, instructions_rect, 1, border_radius=6)
        
        instructions = [
            "SPACE - Start Wave",
            "G - Gene Lab",
            "T - Tutorial",
            "ESC - Pause"
        ]
        
        y_offset = SCREEN_HEIGHT - 100
        for instruction in instructions:
            text = self.font_small.render(instruction, True, (200, 200, 200))
            screen.blit(text, (12, y_offset))
            y_offset += 22