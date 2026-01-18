"""Monster selection and deployment UI"""

import pygame
from config import *
from src.entities.monster_types import MONSTER_TYPES

class MonsterShop:
    """UI for selecting and spawning monsters"""
    
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.Font(None, 24)
        self.selected_monster = None
        
        # Monster costs
        self.costs = {
            'speed': 30,
            'tank': 50,
            'swarm': 20,
            'stealth': 40,
            'flying': 35
        }
        
        # UI positioning
        self.panel_x = SCREEN_WIDTH - 200
        self.panel_y = 10
        self.panel_width = 190
        self.button_height = 50
    
    def render(self, screen):
        """Render monster shop"""
        # Background panel
        panel_height = len(MONSTER_TYPES) * (self.button_height + 5) + 40
        pygame.draw.rect(screen, DARK_GRAY, 
                        (self.panel_x, self.panel_y, self.panel_width, panel_height))
        pygame.draw.rect(screen, WHITE, 
                        (self.panel_x, self.panel_y, self.panel_width, panel_height), 2)
        
        # Title
        title = self.font.render("Deploy Monsters", True, WHITE)
        screen.blit(title, (self.panel_x + 10, self.panel_y + 10))
        
        # Monster buttons
        y_offset = self.panel_y + 40
        for monster_type, monster_class in MONSTER_TYPES.items():
            self.render_monster_button(screen, monster_type, monster_class, y_offset)
            y_offset += self.button_height + 5
    
    def render_monster_button(self, screen, monster_type, monster_class, y):
        """Render individual monster button"""
        cost = self.costs[monster_type]
        can_afford = self.game.dna >= cost
        
        # Button background
        button_rect = pygame.Rect(self.panel_x + 5, y, self.panel_width - 10, self.button_height)
        color = GREEN if can_afford else DARK_GRAY
        pygame.draw.rect(screen, color, button_rect)
        pygame.draw.rect(screen, WHITE, button_rect, 2)
        
        # Monster type text
        type_text = self.font.render(monster_type.capitalize(), True, WHITE)
        screen.blit(type_text, (button_rect.x + 5, button_rect.y + 5))
        
        # Cost text
        cost_text = self.font.render(f"DNA: {cost}", True, YELLOW)
        screen.blit(cost_text, (button_rect.x + 5, button_rect.y + 28))
    
    def handle_click(self, pos):
        """Handle mouse click on shop"""
        x, y = pos
        
        # Check if click is in panel
        if x < self.panel_x:
            return
        
        # Check which button was clicked
        y_offset = self.panel_y + 40
        for i, (monster_type, _) in enumerate(MONSTER_TYPES.items()):
            button_rect = pygame.Rect(self.panel_x + 5, y_offset, 
                                     self.panel_width - 10, self.button_height)
            
            if button_rect.collidepoint(pos):
                cost = self.costs[monster_type]
                if self.game.dna >= cost:
                    self.deploy_monster(monster_type)
                    self.game.dna -= cost
                break
            
            y_offset += self.button_height + 5
    
    def deploy_monster(self, monster_type):
        """Deploy a monster of given type"""
        from src.entities.monster_type import create_monster
        
        spawn_pos = self.game.level.spawn_point
        if spawn_pos:
            x = spawn_pos[0] * GRID_SIZE + GRID_SIZE // 2
            y = spawn_pos[1] * GRID_SIZE + GRID_SIZE // 2
            
            monster = create_monster(monster_type, x, y)
            path = self.game.level.get_path()
            monster.set_path(path)
            
            self.game.monsters.append(monster)