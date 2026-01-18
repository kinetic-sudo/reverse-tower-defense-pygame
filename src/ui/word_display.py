"""Word display component"""

import pygame
from config import *

class WordDisplay:
    """Displays the word with blanks and guessed letters"""
    
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
    
    def render(self, screen):
        """Render the word display"""
        if not self.game.current_word:
            return
        
        # Calculate word display
        word = self.game.current_word
        display_text = ""
        
        for char in word:
            if char == ' ':
                display_text += "   "
            elif char in self.game.guessed_letters:
                display_text += char + " "
            else:
                display_text += "_ "
        
        # Render word
        text_surface = self.font_large.render(display_text, True, TEXT_COLOR)
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(text_surface, text_rect)
        
        # Render hint if available
        if self.game.show_hint:
            hint = self.game.word_manager.get_hint(word)
            hint_surface = self.font_medium.render(hint, True, HINT_COLOR)
            hint_rect = hint_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            screen.blit(hint_surface, hint_rect)
        
        # Render guessed letters
        guessed_text = "Guessed: " + ", ".join(sorted(self.game.guessed_letters))
        guessed_surface = self.font_medium.render(guessed_text, True, LIGHT_GRAY)
        screen.blit(guessed_surface, (20, 100))

