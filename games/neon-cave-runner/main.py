import pygame
import sys

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("霓虹洞穴探险 - Neon Cave Runner")
    clock = pygame.time.Clock()

    from game import NeonCaveRunner
    game = NeonCaveRunner(screen)

    running = True
    last_time = pygame.time.get_ticks()
    while running:
        current_time = pygame.time.get_ticks()
        dt = current_time - last_time
        last_time = current_time

        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_input(event)

        game.update(keys, current_time, dt)
        game.draw()

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
