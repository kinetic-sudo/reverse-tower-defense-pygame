"""Input handling for word guessing"""

import pygame
import string
from config import *

class InputHandler:
    """Handles keyboard input for guessing"""
    
    def __init__(self, game):
        self.game = game
        self.current_input = ""
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
    
    def handle_keydown(self, key):
        """Handle key press"""
        if self.game.game_won or self.game.game_lost:
            return
        
        # Letter input
        if pygame.K_a <= key <= pygame.K_z:
            letter = chr(key - pygame.K_a + ord('a'))
            self.game.guess_letter(letter)
        
        # Backspace
        elif key == pygame.K_BACKSPACE:
            self.current_input = self.current_input[:-1]
        
        # Enter to guess word
        elif key == pygame.K_RETURN:
            if self.current_input:
                self.game.guess_word(self.current_input)
                self.current_input = ""
    
    def handle_text_input(self, text):
        """Handle text input"""
        if text.isalnum():
            self.current_input += text.upper()
            if len(self.current_input) > 20:  # Limit length
                self.current_input = self.current_input[:20]
    
    def render(self, screen):
        """Render input display"""
        # Input box
        input_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT - 150, 400, 50)
        pygame.draw.rect(screen, PANEL_COLOR, input_rect, border_radius=8)
        pygame.draw.rect(screen, BORDER_COLOR, input_rect, 2, border_radius=8)
        
        # Input text
        if self.current_input:
            input_text = self.font_medium.render(self.current_input, True, TEXT_COLOR)
            text_rect = input_text.get_rect(center=input_rect.center)
            screen.blit(input_text, text_rect)
        else:
            placeholder = self.font_medium.render("Type word guess here...", True, GRAY)
            placeholder_rect = placeholder.get_rect(center=input_rect.center)
            screen.blit(placeholder, placeholder_rect)
        
        # Instructions
        font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        inst1 = font_small.render("Type letters to guess, or type full word and press ENTER", True, LIGHT_GRAY)
        inst1_rect = inst1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
        screen.blit(inst1, inst1_rect)

