import pygame
import sys
from game import Game
from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("霓虹洞穴探险 - Neon Cave Runner")
    clock = pygame.time.Clock()
    
    game = Game(screen)
    game.init()
    
    running = True
    while running:
        current_time = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_input(event)
            
        game.update(keys, current_time)
        game.draw()
        
        pygame.display.flip()
        clock.tick(FPS)
        
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
