import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move_x(self):
        """Moves the ball on the x-axis."""
        self.x += self.velocity_x

    def move_y(self):
        """Moves the ball on the y-axis."""
        # --- MODIFIED: Wall check removed ---
        self.y += self.velocity_y
        # --- END MODIFIED ---

    def reset(self):
        """Resets the ball to the center."""
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1 
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        """Returns the ball's rect for collision detection."""
        return pygame.Rect(self.x, self.y, self.width, self.height)