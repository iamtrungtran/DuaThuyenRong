import pygame
import entities
from settings import *
from assets import *

def draw_menu():
    #Vẽ nền màn hình bắt đầu và nút Chơi ngay
    window.blit(bg1, (0, 0))
    window.blit(play_bt, play_btn_pos)

def draw_background():
    #Background & Phao
    window.blit(background, (entities.bg_x, 0))
    window.blit(phao, (entities.phao_x, 0))
    window.blit(phao, (entities.phao_x + phao_width, 0))

def draw_wave():
    window.blit(wave_img, (entities.wave1_x, wave1_y))
    window.blit(wave_img, (entities.wave2_x, wave2_y))

def draw_element():
    window.blit(rock1, (entities.rock1_x, entities.rock1_y))
    window.blit(rock2, (entities.rock2_x, entities.rock2_y))
    window.blit(power, (entities.power1_x, entities.power1_y))
    window.blit(power, (entities.power2_x, entities.power2_y))

def draw_player():
    window.blit(player_1, (0, entities.y_player1))
    window.blit(player_2, (0, entities.y_player2))

def draw_heart():
    if not heart_on:
        return
    #Yellow
    window.blit(label1, (label_x, heart1_y))
    for i in range(entities.heart1):
        window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart1_y))
    #Green
    window.blit(label2, (label_x, heart2_y))
    for i in range(entities.heart2):
        window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart2_y))

def update():
    #Màn hình bắt đầu: chỉ chờ người chơi bấm nút Play
    if entities.state == state_menu:
        entities.update_menu()
        return
    #Kết thúc game: mọi thứ đứng yên, chỉ cho pháo hoa rơi
    if entities.state == state_end:
        entities.update_phao()
        return
    key = pygame.key.get_pressed()
    entities.move_player(key)
    entities.update_rock()
    entities.update_power()
    entities.update_collide()
    entities.update_progress()
    entities.update_background()

def draw_bar():
    window.blit(bar, (bar_x, bar_y))
    window.blit(green_ball, (entities.x_green_ball, green_ball_y))
    window.blit(yellow_ball, (entities.x_yellow_ball, yellow_ball_y))

def draw_phao():
    #Vẽ pháo hoa rơi khi kết thúc game
    for i in range(phao_count):
        img = phao_list[i % len(phao_list)]
        window.blit(img, (entities.xp[i], entities.yp[i]))

def draw_winner():
    #Hiển thị thông báo kết quả khi kết thúc game
    if entities.lose1 and entities.lose2:
        winner_render = winner.render("DRAW", True, draw_color)
    elif entities.lose1:
        winner_render = winner.render("GREEN WIN!", True, text2_color)
    elif entities.lose2:
        winner_render = winner.render("YELLOW WIN!", True, text1_color)
    elif entities.win1 and entities.win2:
        winner_render = winner.render("DRAW", True, draw_color)
    elif entities.win1:
        winner_render = winner.render("YELLOW WIN!", True, text1_color)
    else:
        winner_render = winner.render("GREEN WIN!", True, text2_color)
    window.blit(winner_render, winner_pos)

def draw():
    if entities.state == state_menu:
        draw_menu()
        return
    #Vẽ thuyền sau cùng để sóng, đá không đè lên thuyền
    draw_background()
    draw_wave()
    draw_element()
    draw_player()
    draw_heart()
    draw_bar()
    if entities.state == state_end:
        draw_phao()
        draw_winner()

def play_music():
    nhacnen.set_volume(music_volume)
    nhacnen.play(-1)