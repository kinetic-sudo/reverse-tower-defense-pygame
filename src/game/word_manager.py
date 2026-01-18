"""Word management system"""

import random
from config import EASY_WORDS, MEDIUM_WORDS, HARD_WORDS

class WordManager:
    """Manages word selection and hints"""
    
    def __init__(self):
        self.word_lists = {
            "EASY": EASY_WORDS,
            "MEDIUM": MEDIUM_WORDS,
            "HARD": HARD_WORDS
        }
    
    def get_random_word(self, difficulty="EASY"):
        """Get a random word from the specified difficulty"""
        word_list = self.word_lists.get(difficulty.upper(), EASY_WORDS)
        return random.choice(word_list)
    
    def get_hint(self, word):
        """Generate a hint for the word"""
        # Simple hint: first letter
        return f"Starts with: {word[0]}"

