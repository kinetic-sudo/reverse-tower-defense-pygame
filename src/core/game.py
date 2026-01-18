"""Main game loop and coordination"""

import pygame
from config import *
from src.core.state_manager import StateManager
from src.core.event_handler import EventHandler
from src.map.level import Level
from src.ui.hud import HUD
from src.ui.monster_shop import MonsterShop
from src.ui.gene_lab import GeneLab
from src.systems.spawning import SpawningSystem
from src.systems.combat import CombatSystem
from src.systems.evolution import EvolutionSystem
from src.ai.strategy_selector import StrategySelector

class Game:
    """Main game class handling the game loop"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Core systems
        self.state_manager = StateManager()
        self.event_handler = EventHandler(self)
        
        # Game systems
        self.level = Level()
        self.spawning_system = SpawningSystem(self)
        self.combat_system = CombatSystem(self)
        self.evolution_system = EvolutionSystem(self)
        self.strategy_selector = StrategySelector(self)
        
        # UI
        self.hud = HUD(self)
        self.monster_shop = MonsterShop(self)
        self.gene_lab = GeneLab(self)
        
        # Game state
        self.dna = STARTING_DNA
        self.wave_number = 0
        self.monsters = []
        self.towers = []
        self.projectiles = []
        self.goal_infection = 0
        
    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            # Handle events
            self.event_handler.handle_events()
            
            # Update based on state
            current_state = self.state_manager.current_state
            
            if current_state == "MENU":
                self.update_menu(dt)
            elif current_state == "PLAYING":
                self.update_playing(dt)
            elif current_state == "PAUSED":
                self.update_paused(dt)
            elif current_state == "GENE_LAB":
                self.update_gene_lab(dt)
            elif current_state == "GAME_OVER":
                self.update_game_over(dt)
            
            # Render
            self.render()
            pygame.display.flip()
    
    def update_menu(self, dt):
        """Update menu state"""
        pass
    
    def update_playing(self, dt):
        """Update playing state"""
        # Update monsters
        for monster in self.monsters[:]:
            monster.update(dt)
            if monster.reached_goal:
                self.monster_reached_goal(monster)
                self.monsters.remove(monster)
            elif monster.hp <= 0:
                self.monsters.remove(monster)
        
        # Update towers
        for tower in self.towers:
            tower.update(dt, self.monsters)
        
        # Update projectiles
        for projectile in self.projectiles[:]:
            projectile.update(dt)
            if not projectile.active:
                self.projectiles.remove(projectile)
        
        # Update combat
        self.combat_system.update(dt)
        
        # Update spawning
        self.spawning_system.update(dt)
        
        # Check wave completion
        if not self.monsters and self.spawning_system.wave_complete:
            self.complete_wave()
    
    def update_paused(self, dt):
        """Update paused state"""
        pass
    
    def update_gene_lab(self, dt):
        """Update gene lab state"""
        self.gene_lab.update(dt)
    
    def update_game_over(self, dt):
        """Update game over state"""
        pass
    
    def render(self):
        """Render the game"""
        self.screen.fill(BLACK)
        
        current_state = self.state_manager.current_state
        
        if current_state == "MENU":
            self.render_menu()
        elif current_state in ["PLAYING", "PAUSED"]:
            self.render_playing()
            if current_state == "PAUSED":
                self.render_pause_overlay()
        elif current_state == "GENE_LAB":
            self.render_gene_lab()
        elif current_state == "GAME_OVER":
            self.render_game_over()
    
    def render_menu(self):
        """Render main menu"""
        font = pygame.font.Font(None, 72)
        title = font.render("Reverse Tower Defense", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)
        
        font_small = pygame.font.Font(None, 36)
        start_text = font_small.render("Press SPACE to Start", True, GREEN)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, 400))
        self.screen.blit(start_text, start_rect)
    
    def render_playing(self):
        """Render playing state"""
        # Render level
        self.level.render(self.screen)
        
        # Render towers
        for tower in self.towers:
            tower.render(self.screen)
        
        # Render projectiles
        for projectile in self.projectiles:
            projectile.render(self.screen)
        
        # Render monsters
        for monster in self.monsters:
            monster.render(self.screen)
        
        # Render HUD
        self.hud.render(self.screen)
        
        # Render monster shop
        self.monster_shop.render(self.screen)
    
    def render_pause_overlay(self):
        """Render pause overlay"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        font = pygame.font.Font(None, 72)
        text = font.render("PAUSED", True, WHITE)
        rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(text, rect)
    
    def render_gene_lab(self):
        """Render gene lab"""
        self.gene_lab.render(self.screen)
    
    def render_game_over(self):
        """Render game over screen"""
        font = pygame.font.Font(None, 72)
        text = font.render("GAME OVER", True, RED)
        rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(text, rect)
    
    def monster_reached_goal(self, monster):
        """Handle monster reaching goal"""
        self.dna += DNA_PER_MONSTER_REACHED
        self.goal_infection += 10
        self.evolution_system.record_success(monster)
    
    def complete_wave(self):
        """Complete current wave"""
        self.wave_number += 1
        self.dna += DNA_PER_WAVE
        self.evolution_system.evolve_population()
        
    def quit(self):
        """Quit the game"""
        self.running = False