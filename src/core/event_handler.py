"""Event handling for user input"""

import pygame

class EventHandler:
    """Handles all user input events"""
    
    def __init__(self, game):
        self.game = game
        self.mouse_pos = (0, 0)
        self.mouse_pressed = False
    
    def handle_events(self):
        """Process all pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mousedown(event)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                self.handle_mouseup(event)
            
            elif event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos
    
    def handle_keydown(self, event):
        """Handle key press events"""
        state = self.game.state_manager.current_state
        
        # Global keys
        if event.key == pygame.K_ESCAPE:
            if state == "PLAYING":
                self.game.state_manager.change_state("PAUSED")
            elif state == "PAUSED":
                self.game.state_manager.change_state("PLAYING")
            elif state == "GENE_LAB":
                self.game.state_manager.go_back()
        
        # Menu state
        if state == "MENU":
            if event.key == pygame.K_SPACE:
                self.game.state_manager.change_state("PLAYING")
                self.game.level.load_level(1)
        
        # Playing state
        if state == "PLAYING":
            if event.key == pygame.K_g:
                self.game.state_manager.change_state("GENE_LAB")
            elif event.key == pygame.K_SPACE:
                self.game.spawning_system.start_wave()
    
    def handle_mousedown(self, event):
        """Handle mouse button down"""
        self.mouse_pressed = True
        state = self.game.state_manager.current_state
        
        if state == "PLAYING":
            self.game.monster_shop.handle_click(event.pos)
        elif state == "GENE_LAB":
            self.game.gene_lab.handle_click(event.pos)
    
    def handle_mouseup(self, event):
        """Handle mouse button up"""
        self.mouse_pressed = False
    
    def get_mouse_pos(self):
        """Get current mouse position"""
        return self.mouse_pos