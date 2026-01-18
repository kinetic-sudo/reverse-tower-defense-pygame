"""In-game tutorial system"""

import pygame
from config import *

class Tutorial:
    """Interactive tutorial system"""
    
    def __init__(self, game):
        self.game = game
        self.current_step = 0
        self.completed = False
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        # Tutorial steps
        self.steps = [
            {
                'title': 'Welcome to Reverse Tower Defense!',
                'text': [
                    'This is a REVERSE tower defense game.',
                    '',
                    '🎯 YOUR GOAL: Get monsters to reach the BLUE goal!',
                    '❌ NOT: Stop monsters from reaching the end',
                    '',
                    'You are the ATTACKER, not the defender!',
                    '',
                    'Press SPACE to continue...'
                ],
                'highlight': None
            },
            {
                'title': 'The Map',
                'text': [
                    'Look at the game board:',
                    '',
                    '🟢 GREEN square = Spawn Point (where monsters start)',
                    '🔵 BLUE square = Goal Point (where monsters need to go)',
                    '🔴 RED towers = Enemy defenses (they shoot at your monsters)',
                    '⚫ Gray blocks = Obstacles',
                    '',
                    'Your monsters follow the gray path automatically.',
                    '',
                    'Press SPACE to continue...'
                ],
                'highlight': None
            },
            {
                'title': 'Deploy Monsters',
                'text': [
                    'You can deploy monsters in TWO ways:',
                    '',
                    '1️⃣ MANUAL: Click monster buttons on the RIGHT',
                    '   - Costs DNA (your currency)',
                    '   - Instant deployment',
                    '',
                    '2️⃣ WAVE: Press SPACE to start a wave',
                    '   - FREE (no DNA cost)',
                    '   - Uses evolved monsters',
                    '   - Spawns automatically',
                    '',
                    'Try clicking a monster button now!',
                    'Press SPACE to continue...'
                ],
                'highlight': 'shop'
            },
            {
                'title': 'Monster Types',
                'text': [
                    'You have 5 monster types:',
                    '',
                    '⚡ Speed (30 DNA) - Fast but fragile',
                    '🛡️ Tank (50 DNA) - Slow but armored',
                    '🐛 Swarm (20 DNA) - Cheap swarm units',
                    '👻 Stealth (40 DNA) - Harder to target',
                    '🦇 Flying (35 DNA) - Can take alt paths',
                    '',
                    'Each has different stats!',
                    'Press SPACE to continue...'
                ],
                'highlight': 'shop'
            },
            {
                'title': 'Combat System',
                'text': [
                    'Watch what happens:',
                    '',
                    '🔴 Red towers shoot YELLOW projectiles',
                    '💚 Monsters have health bars above them',
                    '💀 When HP reaches 0, monster dies',
                    '✅ When monster reaches goal, you WIN!',
                    '',
                    'Monsters that reach the goal give you DNA!',
                    '',
                    'Press SPACE to continue...'
                ],
                'highlight': None
            },
            {
                'title': 'Evolution System',
                'text': [
                    '🧬 This is the CORE feature!',
                    '',
                    'When monsters reach the goal:',
                    '  → Their genes are saved',
                    '  → They become "parents"',
                    '',
                    'After each wave:',
                    '  → Best monsters evolve',
                    '  → New generation created',
                    '  → Monsters get STRONGER!',
                    '',
                    'Press G to see Gene Lab anytime!',
                    'Press SPACE to continue...'
                ],
                'highlight': None
            },
            {
                'title': 'Resources',
                'text': [
                    'DNA is your currency:',
                    '',
                    '💰 Start with: 100 DNA',
                    '➕ Earn: +20 per monster reaching goal',
                    '➕ Earn: +50 per completed wave',
                    '➖ Spend: Deploy monsters manually',
                    '',
                    'Top-left shows your DNA, wave number,',
                    'generation, and monster count.',
                    '',
                    'Press SPACE to continue...'
                ],
                'highlight': 'hud'
            },
            {
                'title': 'Game Flow',
                'text': [
                    'Here\'s how to play:',
                    '',
                    '1. Deploy monsters (manual or wave)',
                    '2. Monsters move along path automatically',
                    '3. Towers attack your monsters',
                    '4. Monsters that reach goal = SUCCESS!',
                    '5. After wave, evolution happens',
                    '6. Repeat with stronger monsters!',
                    '',
                    'Press SPACE to start playing!'
                ],
                'highlight': None
            }
        ]
    
    def update(self, dt):
        """Update tutorial"""
        pass
    
    def handle_keydown(self, key):
        """Handle key press in tutorial"""
        if key == pygame.K_SPACE:
            self.next_step()
            return True
        return False
    
    def next_step(self):
        """Move to next tutorial step"""
        self.current_step += 1
        if self.current_step >= len(self.steps):
            self.completed = True
    
    def reset(self):
        """Reset tutorial"""
        self.current_step = 0
        self.completed = False
    
    def render(self, screen):
        """Render tutorial overlay"""
        if self.completed:
            return
        
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        step = self.steps[self.current_step]
        
        # Title
        title = self.font_large.render(step['title'], True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title, title_rect)
        
        # Text content
        y_offset = 180
        for line in step['text']:
            if line:
                color = WHITE
                if '🎯' in line or '✅' in line or 'SUCCESS' in line:
                    color = GREEN
                elif '❌' in line or '💀' in line:
                    color = RED
                elif '🧬' in line or '💰' in line:
                    color = PURPLE
                
                text = self.font_small.render(line, True, color)
                text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                screen.blit(text, text_rect)
            y_offset += 30
        
        # Highlight specific areas
        if step['highlight'] == 'shop':
            # Highlight monster shop
            shop_x = SCREEN_WIDTH - 200
            shop_y = 10
            highlight_rect = pygame.Rect(shop_x - 5, shop_y - 5, 200, 300)
            pygame.draw.rect(screen, YELLOW, highlight_rect, 4)
            
            arrow_points = [
                (shop_x - 20, shop_y + 50),
                (shop_x - 5, shop_y + 50),
                (shop_x - 10, shop_y + 45),
                (shop_x - 10, shop_y + 55)
            ]
            pygame.draw.polygon(screen, YELLOW, arrow_points)
        
        elif step['highlight'] == 'hud':
            # Highlight HUD
            highlight_rect = pygame.Rect(5, 5, 250, 180)
            pygame.draw.rect(screen, YELLOW, highlight_rect, 4)
            
            arrow_points = [
                (260, 50),
                (275, 50),
                (270, 45),
                (270, 55)
            ]
            pygame.draw.polygon(screen, YELLOW, arrow_points)
        
        # Instructions at bottom
        instruction = self.font_medium.render("Press SPACE to continue...", True, GREEN)
        instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(instruction, instruction_rect)

