"""Main game class for Pixelary Word Guessing Game"""

import pygame
import random
from config import *
from src.core.state_manager import StateManager
from src.core.event_handler import EventHandler
from src.game.word_manager import WordManager
from src.ui.word_display import WordDisplay
from src.ui.input_handler import InputHandler
from src.ui.score_display import ScoreDisplay

class Game:
    """Main game class"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Core systems
        self.state_manager = StateManager()
        self.event_handler = EventHandler(self)
        
        # Game systems
        self.word_manager = WordManager()
        self.word_display = WordDisplay(self)
        self.input_handler = InputHandler(self)
        self.score_display = ScoreDisplay(self)
        
        # Game state
        self.difficulty = "EASY"
        self.score = 0
        self.current_word = None
        self.guessed_letters = set()
        self.wrong_guesses = 0
        self.game_won = False
        self.game_lost = False
        self.show_hint = False
        self.hint_timer = 0.0
        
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
            elif current_state == "GAME_OVER":
                self.update_game_over(dt)
            
            # Render
            self.render()
            pygame.display.flip()
    
    def start_new_game(self, difficulty="EASY"):
        """Start a new game with given difficulty"""
        self.difficulty = difficulty
        self.score = 0
        self.new_word()
        self.state_manager.change_state("PLAYING")
    
    def new_word(self):
        """Get a new word"""
        self.current_word = self.word_manager.get_random_word(self.difficulty)
        self.guessed_letters = set()
        self.wrong_guesses = 0
        self.game_won = False
        self.game_lost = False
        self.show_hint = False
        self.hint_timer = 0.0
    
    def guess_letter(self, letter):
        """Process a letter guess"""
        if letter in self.guessed_letters:
            return  # Already guessed
        
        letter = letter.upper()
        self.guessed_letters.add(letter)
        
        if letter in self.current_word:
            # Check if word is complete
            if all(c in self.guessed_letters or c == ' ' for c in self.current_word):
                self.game_won = True
                self.score += POINTS_CORRECT
                if not self.show_hint:
                    self.score += POINTS_BONUS
        else:
            self.wrong_guesses += 1
            if self.wrong_guesses >= MAX_WRONG_GUESSES:
                self.game_lost = True
    
    def guess_word(self, word):
        """Process a full word guess"""
        if word.upper() == self.current_word:
            self.game_won = True
            self.score += POINTS_CORRECT
            if not self.show_hint:
                self.score += POINTS_BONUS
        else:
            self.wrong_guesses += 1
            if self.wrong_guesses >= MAX_WRONG_GUESSES:
                self.game_lost = True
    
    def update_menu(self, dt):
        """Update menu state"""
        pass
    
    def update_playing(self, dt):
        """Update playing state"""
        # Update hint timer
        if not self.show_hint and not self.game_won and not self.game_lost:
            self.hint_timer += dt
            if self.hint_timer >= HINT_REVEAL_TIME:
                self.show_hint = True
        
        # Check game over conditions
        if self.game_won or self.game_lost:
            # Auto transition to game over after delay
            pass
    
    def update_game_over(self, dt):
        """Update game over state"""
        pass
    
    def render(self):
        """Render the game"""
        self.screen.fill(BG_COLOR)
        
        current_state = self.state_manager.current_state
        
        if current_state == "MENU":
            self.render_menu()
        elif current_state == "PLAYING":
            self.render_playing()
        elif current_state == "GAME_OVER":
            self.render_game_over()
    
    def render_menu(self):
        """Render main menu"""
        # Title
        font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        title = font_large.render("PIXELARY", True, PIXEL_CYAN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        subtitle = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        sub = subtitle.render("Guess The Word", True, PIXEL_YELLOW)
        sub_rect = sub.get_rect(center=(SCREEN_WIDTH // 2, 220))
        self.screen.blit(sub, sub_rect)
        
        # Difficulty buttons
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        difficulties = ["EASY", "MEDIUM", "HARD"]
        y_start = 300
        
        for i, diff in enumerate(difficulties):
            y = y_start + i * 80
            button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, y, 200, 60)
            
            # Button background
            pygame.draw.rect(self.screen, PANEL_COLOR, button_rect, border_radius=8)
            pygame.draw.rect(self.screen, BORDER_COLOR, button_rect, 3, border_radius=8)
            
            # Button text
            text = font_medium.render(diff, True, TEXT_COLOR)
            text_rect = text.get_rect(center=button_rect.center)
            self.screen.blit(text, text_rect)
        
        # Instructions
        font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        inst = font_small.render("Click a difficulty to start", True, LIGHT_GRAY)
        inst_rect = inst.get_rect(center=(SCREEN_WIDTH // 2, 550))
        self.screen.blit(inst, inst_rect)
    
    def render_playing(self):
        """Render playing state"""
        # Score display
        self.score_display.render(self.screen)
        
        # Word display
        self.word_display.render(self.screen)
        
        # Input handler
        self.input_handler.render(self.screen)
        
        # Wrong guesses indicator
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        wrong_text = font_medium.render(f"Wrong: {self.wrong_guesses}/{MAX_WRONG_GUESSES}", True, WRONG_COLOR)
        self.screen.blit(wrong_text, (20, SCREEN_HEIGHT - 100))
        
        # Hint indicator
        if self.show_hint:
            hint_text = font_medium.render("Hint Available!", True, HINT_COLOR)
            self.screen.blit(hint_text, (20, SCREEN_HEIGHT - 60))
        
        # Game over overlay
        if self.game_won:
            self.render_win_overlay()
        elif self.game_lost:
            self.render_lose_overlay()
    
    def render_win_overlay(self):
        """Render win overlay"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        win_text = font_large.render("CORRECT!", True, CORRECT_COLOR)
        win_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(win_text, win_rect)
        
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        word_text = font_medium.render(f"The word was: {self.current_word}", True, TEXT_COLOR)
        word_rect = word_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(word_text, word_rect)
        
        next_text = font_medium.render("Press SPACE for next word", True, PIXEL_YELLOW)
        next_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(next_text, next_rect)
    
    def render_lose_overlay(self):
        """Render lose overlay"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        lose_text = font_large.render("GAME OVER", True, WRONG_COLOR)
        lose_rect = lose_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(lose_text, lose_rect)
        
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        word_text = font_medium.render(f"The word was: {self.current_word}", True, TEXT_COLOR)
        word_rect = word_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(word_text, word_rect)
        
        restart_text = font_medium.render("Press R to restart", True, PIXEL_YELLOW)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def render_game_over(self):
        """Render game over screen"""
        font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        game_over = font_large.render("GAME OVER", True, WRONG_COLOR)
        go_rect = game_over.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(game_over, go_rect)
        
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        score_text = font_medium.render(f"Final Score: {self.score}", True, TEXT_COLOR)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        restart_text = font_medium.render("Press R to restart", True, PIXEL_YELLOW)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def quit(self):
        """Quit the game"""
        self.running = False
