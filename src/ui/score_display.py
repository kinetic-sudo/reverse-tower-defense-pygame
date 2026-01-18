"""Score display component"""

import pygame
from config import *

class ScoreDisplay:
    """Displays score and game info"""
    
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
    
    def render(self, screen):
        """Render score display"""
        # Score
        score_text = self.font_large.render(f"Score: {self.game.score}", True, PIXEL_YELLOW)
        screen.blit(score_text, (20, 20))
        
        # Difficulty
        diff_text = self.font_medium.render(f"Difficulty: {self.game.difficulty}", True, PIXEL_CYAN)
        screen.blit(diff_text, (20, 70))
        
        # Back to menu
        menu_text = self.font_medium.render("ESC - Menu", True, LIGHT_GRAY)
        screen.blit(menu_text, (SCREEN_WIDTH - 150, 20))

