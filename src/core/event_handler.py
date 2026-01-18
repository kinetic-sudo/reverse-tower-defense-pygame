"""Event handling for user input"""

import pygame
from config import SCREEN_WIDTH

class EventHandler:
    """Handles all user input events"""
    
    def __init__(self, game):
        self.game = game
    
    def handle_events(self):
        """Process all pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mousedown(event)
            
            elif event.type == pygame.TEXTINPUT:
                self.game.input_handler.handle_text_input(event.text)
    
    def handle_keydown(self, event):
        """Handle key press events"""
        state = self.game.state_manager.current_state
        
        # Global keys
        if event.key == pygame.K_ESCAPE:
            if state == "PLAYING":
                self.game.state_manager.change_state("MENU")
            elif state == "GAME_OVER":
                self.game.state_manager.change_state("MENU")
        
        # Menu state
        if state == "MENU":
            pass  # Mouse clicks handled separately
        
        # Playing state
        if state == "PLAYING":
            # Letter guessing
            self.game.input_handler.handle_keydown(event.key)
            
            # Next word after win
            if event.key == pygame.K_SPACE and self.game.game_won:
                self.game.new_word()
            
            # Restart after loss
            if event.key == pygame.K_r and self.game.game_lost:
                self.game.new_word()
        
        # Game over state
        if state == "GAME_OVER":
            if event.key == pygame.K_r:
                self.game.state_manager.change_state("MENU")
    
    def handle_mousedown(self, event):
        """Handle mouse button down"""
        state = self.game.state_manager.current_state
        
        if state == "MENU":
            # Check difficulty button clicks
            difficulties = ["EASY", "MEDIUM", "HARD"]
            y_start = 300
            
            for i, diff in enumerate(difficulties):
                y = y_start + i * 80
                button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, y, 200, 60)
                
                if button_rect.collidepoint(event.pos):
                    self.game.start_new_game(diff)
                    break
