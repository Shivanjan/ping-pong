import pygame
from game.game_engine import GameEngine

# Initialize pygame and mixer
pygame.init()
pygame.mixer.init()  # 🔊 Needed for sounds

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

clock = pygame.time.Clock()
FPS = 60

engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Replay keys for Task 3
            if engine.replay_mode:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        engine.winning_score = 3
                        engine.reset_game()
                    elif event.key == pygame.K_5:
                        engine.winning_score = 5
                        engine.reset_game()
                    elif event.key == pygame.K_7:
                        engine.winning_score = 7
                        engine.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        running = False

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
