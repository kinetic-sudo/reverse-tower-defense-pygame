"""Game state management"""

class StateManager:
    """Manages game states and transitions"""
    
    STATES = ["MENU", "PLAYING", "PAUSED", "GENE_LAB", "GAME_OVER"]
    
    def __init__(self):
        self.current_state = "MENU"
        self.previous_state = None
        self.state_history = []
    
    def change_state(self, new_state):
        """Change to a new state"""
        if new_state not in self.STATES:
            raise ValueError(f"Invalid state: {new_state}")
        
        self.state_history.append(self.current_state)
        self.previous_state = self.current_state
        self.current_state = new_state
    
    def go_back(self):
        """Return to previous state"""
        if self.state_history:
            self.current_state = self.state_history.pop()
            return True
        return False
    
    def is_state(self, state):
        """Check if current state matches"""
        return self.current_state == state