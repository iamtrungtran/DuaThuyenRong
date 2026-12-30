import pygame
import sys
import random
pygame.init()

def reset_rock(num):
    global rock1_x, rock1_y, rock2_x, rock2_y
    if num == 1:
        rock1_x = 900
        rock1_y = random.randint(130, 350)
    elif num == 2:
        rock2_x = 900
        rock2_y = random.randint(430, 620)

def collide_check(num):
    global y_player1, y_player2
    global rock1_x, rock1_y, rock2_x, rock2_y
    global power1_x, power1_y, power2_x, power2_y
    #Player1
    thuyen_xanh_react = pygame.Rect(0, y_player1, 120, 50)
    rock1_react = pygame.Rect(rock1_x, rock1_y, 60, 30)
    power1_react = pygame.Rect(power1_x, power1_y, 40, 40)
    #Player2
    thuyen_vang_react = pygame.Rect(0, y_player2, 120, 50)
    rock2_react = pygame.Rect(rock2_x, rock2_y, 60, 30)
    power2_react = pygame.Rect(power2_x, power2_y, 40, 40)
    #Kiểm tra va chạm giữa thuyền rồng vàng và đá 1
    if num == 1:
        if thuyen_xanh_react.colliderect(rock1_react):
            return True
    elif num == 2:
        if thuyen_vang_react.colliderect(rock2_react):
            return True
    elif num == 3:
        if thuyen_xanh_react.colliderect(power1_react):
            return True
    elif num == 4:
        if thuyen_vang_react.colliderect(power2_react):
            return True
    return False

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
speed1 = speed2 = 5
wave_img = pygame.image.load("Data/water.png")
wave1_x = wave2_x = 0
rock1 = rock2 = pygame.transform.scale(pygame.image.load("Data/rocks.svg"), (60, 30))
rock1_x = rock2_x = 900
rock1_y = random.randint(130, 350)
rock2_y = random.randint(430, 620)
power = pygame.transform.scale(pygame.image.load("Data/NangLuong.svg"), (40, 40))
power1_x = power2_x = 900
power1_y = random.randint(130, 350)
power2_y = random.randint(430, 620)
count1 = count2 = 0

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
    if key[pygame.K_w] and 135<= y_player1 <= 345:
        y_player1 -= 5
    elif key[pygame.K_s] and 130<= y_player1 <= 340:
        y_player1 += 5
    elif key[pygame.K_UP] and 396 <= y_player2 <= 610:
        y_player2 -= 5
    elif key[pygame.K_DOWN] and 395 <= y_player2 <= 609:
        y_player2 += 5
    #Element
    window.blit(wave_img, (wave1_x, 130))
    window.blit(wave_img, (wave2_x, 400))
    wave1_x -= speed1
    wave2_x -= speed2
    if wave1_x < -1022:
        wave1_x = 0
        wave2_x = 0
    if rock1_x < 0:
        reset_rock(1)
    if rock2_x < 0:
        reset_rock(2)
    if collide_check(1):
        speed1 -= 1
        reset_rock(1)
    elif collide_check(2):
        speed2 -= 1
        reset_rock(2)
    elif collide_check(3):
        speed1 += 0.1
    elif collide_check(4):
        speed2 += 0.1
    window.blit(rock1, (rock1_x, rock1_y))
    window.blit(rock2, (rock2_x, rock2_y))
    rock1_x -= speed1
    rock2_x -= speed2
    window.blit(power, (power1_x, power1_y))
    window.blit(power, (power2_x, power2_y))
    power1_x -= speed1
    power2_x -= speed2
    if power1_x < -50:
        count1 += 1
        if count1 == 360:
            power1_x = 900
            power1_y = random.randint(130, 350)
            count = 0
    if power2_x < -50:
        count2 += 1
        print(count2)
        if count2 == 360:
            power2_x = 900
            power2_x = 900
            power2_y = random.randint(430, 620)

    pygame.display.update()