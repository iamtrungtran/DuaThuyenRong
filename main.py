import pygame
import sys
pygame.init()
import game
import entities
from settings import fps, state_end

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    game.update()
    game.draw()
    pygame.display.update()
    if entities.state == state_end:
        if entities.lose1 and entities.lose2:
            print("Hòa! Cả hai thuyền đều hết tim")
        elif entities.lose1:
            print("Thuyền vàng (Player 1) thua!")
        elif entities.lose2:
            print("Thuyền xanh (Player 2) thua!")
        elif entities.win1 and entities.win2:
            print("Hòa! Cả hai thuyền cùng về đích")
        elif entities.win1:
            print("Thuyền vàng (Player 1) về đích trước!")
        else:
            print("Thuyền xanh (Player 2) về đích trước!")
        pygame.quit()
        sys.exit()
    clock.tick(fps)
