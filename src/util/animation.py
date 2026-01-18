"""Animation utilities for sprite animation"""

import pygame

class Animation:
    """Handles sprite animation"""
    
    def __init__(self, frames, frame_duration=0.1):
        self.frames = frames
        self.frame_duration = frame_duration
        self.current_frame = 0
        self.time_accumulated = 0
        self.playing = True
        self.loop = True
    
    def update(self, dt):
        """Update animation"""
        if not self.playing:
            return
        
        self.time_accumulated += dt
        
        if self.time_accumulated >= self.frame_duration:
            self.time_accumulated = 0
            self.current_frame += 1
            
            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.frames) - 1
                    self.playing = False
    
    def get_current_frame(self):
        """Get current animation frame"""
        return self.frames[self.current_frame]
    
    def reset(self):
        """Reset animation to beginning"""
        self.current_frame = 0
        self.time_accumulated = 0
        self.playing = True

class SpriteSheet:
    """Manages sprite sheets"""
    
    def __init__(self, filename, frame_width, frame_height):
        self.sheet = pygame.image.load(filename)
        self.frame_width = frame_width
        self.frame_height = frame_height
    
    def get_frame(self, x, y):
        """Get a single frame from sprite sheet"""
        rect = pygame.Rect(x * self.frame_width, y * self.frame_height,
                          self.frame_width, self.frame_height)
        frame = pygame.Surface((self.frame_width, self.frame_height))
        frame.blit(self.sheet, (0, 0), rect)
        return frame
    
    def get_animation_frames(self, y, num_frames):
        """Get a row of frames for animation"""
        frames = []
        for x in range(num_frames):
            frames.append(self.get_frame(x, y))
        return frames