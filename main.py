import pygame
import sys
pygame.init()

window = pygame.display.set_mode((900, 686))
pygame.display.set_caption("Đua thuyền rồng")
thuyen_vang = pygame.image.load("Data/Yellow.png")
pygame.display.set_icon(thuyen_vang)
background = pygame.image.load("Data/HoTay.jpg")
phao = pygame.image.load("Data/Phao.png")
bg_x = 0
phao_x = 0
player_1 = pygame.transform.scale(thuyen_vang, (120, 50))
y_player1 = 250
player_2 = pygame.transform.scale(pygame.image.load("Data\Green.png"), (120, 50))
y_player2 = 500

while True:
    event = pygame.event.poll()
    if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()
    #Background & Phao Moving
    window.blit(background, (bg_x, 0))
    bg_x -= 1
    if bg_x < -1022:
        bg_x = 0
    window.blit(phao, (phao_x, 0))
    window.blit(phao, (phao_x + 1023, 0))
    phao_x -= 1
    if phao_x < -1022:
        phao_x = 0
    #Player
    window.blit(player_1, (0, y_player1))
    window.blit(player_2, (0, y_player2))
    key = pygame.key.get_pressed()
    if key[pygame.K_w] and 110 <= y_player1 <= 351:
        y_player1 -= 1.5
    elif key[pygame.K_s] and 109 <= y_player1 <= 350:
        y_player1 += 1.5
    elif key[pygame.K_UP] and 381 <= y_player2 <= 610:
        y_player2 -= 1.5
    elif key[pygame.K_DOWN] and 380 <= y_player2 <= 609:
        y_player2 += 1.5

    pygame.display.update()

