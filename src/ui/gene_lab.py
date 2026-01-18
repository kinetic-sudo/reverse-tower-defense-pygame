"""Gene lab UI for evolution visualization"""

import pygame
from config import *

class GeneLab:
    """Interface for viewing and manipulating evolution"""
    
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        self.selected_specimen = None
    
    def update(self, dt):
        """Update gene lab state"""
        pass
    
    def render(self, screen):
        """Render gene lab interface"""
        screen.fill(BLACK)
        
        # Title
        title = self.font_large.render("GENE LAB", True, GREEN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 50))
        screen.blit(title, title_rect)
        
        # Generation info
        gen_text = self.font_medium.render(
            f"Generation: {self.game.evolution_system.generation}", 
            True, WHITE
        )
        screen.blit(gen_text, (50, 120))
        
        # Population stats
        self.render_population_stats(screen)
        
        # Best specimen
        self.render_best_specimen(screen)
        
        # Instructions
        instruction = self.font_small.render("Press ESC to return", True, GRAY)
        screen.blit(instruction, (50, SCREEN_HEIGHT - 50))
    
    def render_population_stats(self, screen):
        """Render population statistics"""
        population = self.game.evolution_system.population
        
        if not population:
            return
        
        # Calculate averages
        avg_hp = sum(ind['genes']['hp'] for ind in population) / len(population)
        avg_speed = sum(ind['genes']['speed'] for ind in population) / len(population)
        avg_armor = sum(ind['genes']['armor'] for ind in population) / len(population)
        
        stats = [
            f"Population Size: {len(population)}",
            f"Avg HP: {avg_hp:.1f}",
            f"Avg Speed: {avg_speed:.2f}",
            f"Avg Armor: {avg_armor:.1f}"
        ]
        
        y_offset = 180
        for stat in stats:
            text = self.font_small.render(stat, True, WHITE)
            screen.blit(text, (50, y_offset))
            y_offset += 30
    
    def render_best_specimen(self, screen):
        """Render best performing specimen"""
        best_genes = self.game.evolution_system.get_best_genes()
        
        if not best_genes:
            return
        
        # Title
        title = self.font_medium.render("Best Specimen", True, YELLOW)
        screen.blit(title, (SCREEN_WIDTH // 2, 180))
        
        # Visual representation
        x_center = SCREEN_WIDTH // 2 + 100
        y_center = 320
        
        size = best_genes.get('size', 20)
        color = best_genes.get('color', RED)
        pygame.draw.circle(screen, color, (x_center, y_center), size)
        
        # Stats
        stats = [
            f"HP: {best_genes['hp']}",
            f"Speed: {best_genes['speed']:.2f}",
            f"Armor: {best_genes['armor']}",
            f"Size: {best_genes['size']}",
            f"Ability: {best_genes.get('ability', 'None')}"
        ]
        
        y_offset = 400
        for stat in stats:
            text = self.font_small.render(stat, True, WHITE)
            text_rect = text.get_rect(center=(x_center, y_offset))
            screen.blit(text, text_rect)
            y_offset += 30
    
    def handle_click(self, pos):
        """Handle mouse click in gene lab"""
        pass