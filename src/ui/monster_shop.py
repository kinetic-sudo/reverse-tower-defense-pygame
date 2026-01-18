"""Monster selection and deployment UI"""

import pygame
import math
from config import *
from src.entities.monster_type import MONSTER_TYPES
from src.util.glow_effects import draw_glow_rect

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
        self.panel_x = SCREEN_WIDTH - 220
        self.panel_y = 10
        self.panel_width = 210
        self.button_height = 55
        self.hover_time = 0.0
    
    def render(self, screen):
        """Render monster shop with modern UI"""
        self.hover_time += 0.02
        
        # Background panel with gradient effect
        panel_height = len(MONSTER_TYPES) * (self.button_height + 8) + 50
        panel_rect = pygame.Rect(self.panel_x, self.panel_y, self.panel_width, panel_height)
        
        # Dark background with glow
        panel_surface = pygame.Surface((self.panel_width, panel_height), pygame.SRCALPHA)
        pygame.draw.rect(panel_surface, (*UI_BG[:3], 240), 
                        (0, 0, self.panel_width, panel_height), border_radius=8)
        screen.blit(panel_surface, (self.panel_x, self.panel_y))
        
        # Glowing border
        draw_glow_rect(screen, panel_rect, UI_BORDER, glow_size=3)
        pygame.draw.rect(screen, UI_BORDER, panel_rect, 2, border_radius=8)
        
        # Title with glow
        title_font = pygame.font.Font(None, 28)
        title = title_font.render("DEPLOY MONSTERS", True, NEON_CYAN)
        title_glow = title_font.render("DEPLOY MONSTERS", True, (*NEON_CYAN, 100))
        screen.blit(title_glow, (self.panel_x + 13, self.panel_y + 13))
        screen.blit(title, (self.panel_x + 12, self.panel_y + 12))
        
        # Monster buttons
        y_offset = self.panel_y + 45
        for monster_type, monster_class in MONSTER_TYPES.items():
            self.render_monster_button(screen, monster_type, monster_class, y_offset)
            y_offset += self.button_height + 8
    
    def render_monster_button(self, screen, monster_type, monster_class, y):
        """Render individual monster button with modern design"""
        cost = self.costs[monster_type]
        can_afford = self.game.dna >= cost
        
        # Button background
        button_rect = pygame.Rect(self.panel_x + 8, y, self.panel_width - 16, self.button_height)
        
        # Button color based on affordance
        if can_afford:
            # Glowing green when affordable
            pulse = int(180 + 30 * math.sin(self.hover_time * 2))
            bg_color = (0, pulse, 50, 200)
            border_color = NEON_GREEN
        else:
            # Dark when can't afford
            bg_color = (40, 30, 30, 200)
            border_color = (100, 50, 50)
        
        # Draw button background
        button_surface = pygame.Surface((button_rect.width, button_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(button_surface, bg_color, 
                        (0, 0, button_rect.width, button_rect.height), border_radius=6)
        screen.blit(button_surface, (button_rect.x, button_rect.y))
        
        # Glowing border
        if can_afford:
            draw_glow_rect(screen, button_rect, border_color, glow_size=2)
        pygame.draw.rect(screen, border_color, button_rect, 2, border_radius=6)
        
        # Monster type text
        type_font = pygame.font.Font(None, 22)
        type_text = type_font.render(monster_type.upper(), True, BRIGHT_WHITE)
        screen.blit(type_text, (button_rect.x + 10, button_rect.y + 8))
        
        # Cost text with icon effect
        cost_font = pygame.font.Font(None, 20)
        cost_text = cost_font.render(f"DNA: {cost}", True, NEON_YELLOW)
        screen.blit(cost_text, (button_rect.x + 10, button_rect.y + 32))
    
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