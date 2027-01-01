import pygame
import entities
from settings import *
from assets import *

bg_x = 0
phao_x = 0
wave1_x = wave2_x = 0

def draw_background():
    global bg_x, phao_x
    #Background & Phao Moving
    window.blit(background, (bg_x, 0))
    bg_x -= 1
    if bg_x < -loop_width:
        bg_x = 0
    window.blit(phao, (phao_x, 0))
    window.blit(phao, (phao_x + phao_width, 0))
    phao_x -= 1
    if phao_x < -loop_width:
        phao_x = 0

def draw_wave():
    global wave1_x, wave2_x
    window.blit(wave_img, (wave1_x, wave1_y))
    window.blit(wave_img, (wave2_x, wave2_y))
    wave1_x -= entities.speed1
    wave2_x -= entities.speed2
    #Mỗi làn tự reset riêng để không bị lệch nhịp
    if wave1_x < -loop_width:
        wave1_x = 0
    if wave2_x < -loop_width:
        wave2_x = 0

def draw_element():
    window.blit(rock1, (entities.rock1_x, entities.rock1_y))
    window.blit(rock2, (entities.rock2_x, entities.rock2_y))
    window.blit(power, (entities.power1_x, entities.power1_y))
    window.blit(power, (entities.power2_x, entities.power2_y))

def draw_player():
    window.blit(player_1, (0, entities.y_player1))
    window.blit(player_2, (0, entities.y_player2))

def draw_heart():
    #Yellow
    window.blit(label1, (label_x, heart1_y))
    for i in range(entities.heart1):
        window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart1_y))
    #Green
    window.blit(label2, (label_x, heart2_y))
    for i in range(entities.heart2):
        window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart2_y))

def update():
    #Chỉ cập nhật khi đang chơi, kết thúc thì mọi thứ đứng yên
    if entities.state != state_playing:
        return
    key = pygame.key.get_pressed()
    entities.move_player(key)
    entities.update_rock()
    entities.update_power()
    entities.update_collide()
    entities.update_progress()

def draw_bar():
    window.blit(bar, (bar_x, bar_y))
    window.blit(green_ball, (entities.x_green_ball, green_ball_y))
    window.blit(yellow_ball, (entities.x_yellow_ball, yellow_ball_y))

def draw():
    #Vẽ thuyền sau cùng để sóng, đá không đè lên thuyền
    draw_background()
    draw_wave()
    draw_element()
    draw_player()
    draw_heart()
    draw_bar()
