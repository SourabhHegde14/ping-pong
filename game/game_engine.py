import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        
        self.winning_score = 3
        self.winner = None
        self.game_state = "playing"

        self.game_over_font = pygame.font.SysFont("Arial", 60)
        self.replay_font = pygame.font.SysFont("Arial", 24)
        
        # --- New for Task 4: Load Sounds ---
        try:
            self.hit_sound = pygame.mixer.Sound("paddle_hit.wav")
            self.wall_sound = pygame.mixer.Sound("wall_bounce.wav")
            self.score_sound = pygame.mixer.Sound("score.wav")
        except pygame.error as e:
            print(f"Warning: Could not load sound files. {e}")
            # Create dummy sound objects if files fail to load
            self.hit_sound = pygame.mixer.Sound(buffer=b"")
            self.wall_sound = pygame.mixer.Sound(buffer=b"")
            self.score_sound = pygame.mixer.Sound(buffer=b"")
        # --- End New ---

    def handle_input(self):
        if self.game_state != "playing":
            return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_state != "playing":
            return

        # Move ball on X axis
        self.ball.move_x()

        # Check for X-axis collision (paddles)
        ball_rect = self.ball.rect()
        if ball_rect.colliderect(self.player.rect()):
            if self.ball.velocity_x < 0:
                self.ball.x = self.player.rect().right
                self.ball.velocity_x *= -1
                self.hit_sound.play() # --- Play Sound ---
        
        if ball_rect.colliderect(self.ai.rect()):
            if self.ball.velocity_x > 0:
                self.ball.x = self.ai.rect().left - self.ball.width
                self.ball.velocity_x *= -1
                self.hit_sound.play() # --- Play Sound ---

        # Move ball on Y axis
        self.ball.move_y()

        # --- New for Task 4: Wall Collision Logic ---
        if self.ball.y <= 0 or self.ball.y + self.ball.height >= self.height:
            self.ball.velocity_y *= -1
            self.wall_sound.play() # --- Play Sound ---
        # --- End New ---

        # Check for scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.score_sound.play() # --- Play Sound ---
            if self.ai_score == self.winning_score:
                self.winner = "AI"
                self.game_state = "replay_menu" 
            else:
                self.ball.reset()

        elif self.ball.x >= self.width:
            self.player_score += 1
            self.score_sound.play() # --- Play Sound ---
            if self.player_score == self.winning_score:
                self.winner = "Player"
                self.game_state = "replay_menu"
            else:
                self.ball.reset()

        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Basic game rendering
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

        # If in replay menu state, draw the menu
        if self.game_state == "replay_menu":
            win_text = self.game_over_font.render(f"{self.winner} Wins!", True, WHITE)
            win_rect = win_text.get_rect(center=(self.width // 2, self.height // 2 - 50))
            screen.blit(win_text, win_rect)

            opt_text = self.replay_font.render("Play Again? Best of: [3] [5] [7]   |   [ESC] to Exit", True, WHITE)
            opt_rect = opt_text.get_rect(center=(self.width // 2, self.height // 2 + 30))
            screen.blit(opt_text, opt_rect)

    def reset_game(self, new_winning_score):
        """Resets the game for a new round."""
        self.winning_score = new_winning_score
        self.player_score = 0
        self.ai_score = 0
        self.winner = None
        self.game_state = "playing"
        self.ball.reset()