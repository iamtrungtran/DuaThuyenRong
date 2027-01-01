import pygame
import random
from settings import *

#Player
y_player1 = 250
y_player2 = 500
speed1 = speed2 = start_speed
heart1 = heart2 = start_heart
lose1 = lose2 = False

#Rock
rock1_x = rock2_x = window_width
rock1_y = random.randint(lane1_min_y, lane1_max_y)
rock2_y = random.randint(lane2_min_y, lane2_max_y)

#Power
power1_x = power2_x = window_width
power1_y = random.randint(lane1_min_y, lane1_max_y)
power2_y = random.randint(lane2_min_y, lane2_max_y)
count1 = count2 = 0

#State
state = state_playing

#Bar
count = 0
x_yellow_ball = x_green_ball = bar_x
win1 = win2 = False

def reset_rock(num):
    global rock1_x, rock1_y, rock2_x, rock2_y
    if num == 1:
        rock1_x = window_width
        rock1_y = random.randint(lane1_min_y, lane1_max_y)
    elif num == 2:
        rock2_x = window_width
        rock2_y = random.randint(lane2_min_y, lane2_max_y)

def reset_power(num):
    global power1_x, power1_y, power2_x, power2_y
    global count1, count2
    if num == 1:
        power1_x = window_width
        power1_y = random.randint(lane1_min_y, lane1_max_y)
        count1 = 0
    elif num == 2:
        power2_x = window_width
        power2_y = random.randint(lane2_min_y, lane2_max_y)
        count2 = 0

def hide_power(num):
    #Ẩn năng lượng sau khi thuyền ăn được, chờ xuất hiện lại
    global power1_x, power2_x
    if num == 1:
        power1_x = power_hide_x
    elif num == 2:
        power2_x = power_hide_x

def collide_check(num):
    global y_player1, y_player2
    global rock1_x, rock1_y, rock2_x, rock2_y
    global power1_x, power1_y, power2_x, power2_y
    #Player1
    thuyen_xanh_react = pygame.Rect(0, y_player1, *boat_size)
    rock1_react = pygame.Rect(rock1_x, rock1_y, *rock_size)
    power1_react = pygame.Rect(power1_x, power1_y, *power_size)
    #Player2
    thuyen_vang_react = pygame.Rect(0, y_player2, *boat_size)
    rock2_react = pygame.Rect(rock2_x, rock2_y, *rock_size)
    power2_react = pygame.Rect(power2_x, power2_y, *power_size)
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

def move_player(key):
    global y_player1, y_player2
    #Player1
    if key[pygame.K_w] and y_player1 > player1_min_y:
        y_player1 -= player_step
    elif key[pygame.K_s] and y_player1 < player1_max_y:
        y_player1 += player_step
    #Player2
    if key[pygame.K_UP] and y_player2 > player2_min_y:
        y_player2 -= player_step
    elif key[pygame.K_DOWN] and y_player2 < player2_max_y:
        y_player2 += player_step

def lose_heart(num):
    #Mất 1 tim, hết tim thì đánh dấu thua và kết thúc game
    global heart1, heart2, lose1, lose2, state
    if num == 1:
        heart1 -= 1
        if heart1 <= 0:
            lose1 = True
    elif num == 2:
        heart2 -= 1
        if heart2 <= 0:
            lose2 = True
    if lose1 or lose2:
        state = state_end

def update_collide():
    global speed1, speed2
    #Đâm đá -> giảm tốc (không nhỏ hơn min_speed) và mất 1 tim
    if collide_check(1):
        speed1 = max(min_speed, speed1 - rock_penalty)
        lose_heart(1)
        reset_rock(1)
    if collide_check(2):
        speed2 = max(min_speed, speed2 - rock_penalty)
        lose_heart(2)
        reset_rock(2)
    #Ăn năng lượng -> tăng tốc 1 lần rồi ẩn năng lượng đi
    if collide_check(3):
        speed1 += power_bonus
        hide_power(1)
    if collide_check(4):
        speed2 += power_bonus
        hide_power(2)

def update_rock():
    global rock1_x, rock2_x
    rock1_x -= speed1
    rock2_x -= speed2
    if rock1_x < 0:
        reset_rock(1)
    if rock2_x < 0:
        reset_rock(2)

def update_power():
    global power1_x, power2_x
    global count1, count2
    power1_x -= speed1
    power2_x -= speed2
    if power1_x < power_out_x:
        count1 += 1
        if count1 >= power_respawn:
            reset_power(1)
    if power2_x < power_out_x:
        count2 += 1
        if count2 >= power_respawn:
            reset_power(2)

def update_progress():
    #Bóng tiến theo tốc độ thuyền, chạm vạch đích thì thắng và kết thúc game
    global x_yellow_ball, x_green_ball
    global win1, win2, state
    x_yellow_ball += speed1 * progress_rate
    x_green_ball += speed2 * progress_rate
    if x_yellow_ball >= finish_x:
        x_yellow_ball = finish_x
        win1 = True
    if x_green_ball >= finish_x:
        x_green_ball = finish_x
        win2 = True
    if win1 or win2:
        state = state_end
