import pygame 
import sys
from src.core.game import Game 

def main():
    """initialize pygame and run the game"""
    pygame.init()

    try:
        game = Game()
        game.run()
    except Exception as e: 
            print(f"An error occurred: {e}")
            import traceback
            traceback.print_exc()
    finally: 
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()