import pygame
import sys
pygame.init()
import game
from settings import fps

clock = pygame.time.Clock()
game.play_music()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        game.handle_event(event)
    game.update()
    game.draw()
    pygame.display.update()
    clock.tick(fps)
