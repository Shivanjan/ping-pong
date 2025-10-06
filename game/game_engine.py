import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.paddle_width = 10
        self.paddle_height = 100
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.font = pygame.font.SysFont("Arial", 30)
        self.big_font = pygame.font.SysFont("Arial", 60, bold=True)

        self.player_score = 0
        self.ai_score = 0
        self.winning_score = 5  # default win target

        # 🔊 Sounds
        self.score_sound = pygame.mixer.Sound("score_count.wav")
        self.victory_sound = pygame.mixer.Sound("victory_sound.wav")

        self.game_over = False
        self.winner_text = ""
        self.replay_mode = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if not self.game_over and not self.replay_mode:
            if keys[pygame.K_w]:
                self.player.move(-10, self.height)
            if keys[pygame.K_s]:
                self.player.move(10, self.height)

    def update(self):
        if self.game_over or self.replay_mode:
            return

        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # Score
        if self.ball.x <= 0:
            self.ai_score += 1
            self.score_sound.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.score_sound.play()
            self.ball.reset()

        self.ai.auto_track(self.ball, self.height)
        self.check_game_over()

    def check_game_over(self):
        if self.player_score == self.winning_score:
            self.game_over = True
            self.winner_text = "Player Wins!"
            self.victory_sound.play()
        elif self.ai_score == self.winning_score:
            self.game_over = True
            self.winner_text = "AI Wins!"
            self.victory_sound.play()

    def reset_game(self):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.player.y = self.height // 2 - self.paddle_height // 2
        self.ai.y = self.height // 2 - self.paddle_height // 2
        self.game_over = False
        self.replay_mode = False

    def render(self, screen):
        screen.fill(BLACK)

        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        # Game Over & Replay (Tasks 2 + 3)
        if self.game_over:
            msg = self.big_font.render(self.winner_text, True, WHITE)
            screen.blit(msg, (self.width // 2 - msg.get_width() // 2,
                              self.height // 2 - msg.get_height() // 2 - 40))

            options = [
                "Press 3 for Best of 3",
                "Press 5 for Best of 5",
                "Press 7 for Best of 7",
                "Press ESC to Exit"
            ]
            for i, opt in enumerate(options):
                opt_text = self.font.render(opt, True, WHITE)
                screen.blit(opt_text, (self.width // 2 - opt_text.get_width() // 2,
                                       self.height // 2 + i * 40))
            self.replay_mode = True
