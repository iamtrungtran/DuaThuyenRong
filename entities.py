import pygame
import random
from settings import *
from assets import rock_sound, power_sound

#Player
y_player1 = player1_start_y
y_player2 = player2_start_y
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
state = state_menu

#Menu
play_rect = pygame.Rect(*play_btn_pos, *play_btn_size)

#Pháo hoa
xp = [random.randint(0, phao_max_x) for _ in range(phao_count)]
yp = [random.randint(-window_height, 0) for _ in range(phao_count)]
phao_speed = [random.randint(phao_min_speed, phao_max_speed) for _ in range(phao_count)]

#Bar
x_yellow_ball = x_green_ball = bar_x
win1 = win2 = False

#Background, Phao & Sóng
bg_x = 0
phao_x = 0
wave1_x = wave2_x = 0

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
    #Đâm đá -> giảm tốc (không nhỏ hơn min_speed), mất 1 tim và phát tiếng va chạm
    if collide_check(1):
        rock_sound.play()
        speed1 = max(min_speed, speed1 - rock_penalty)
        if heart_on:
            lose_heart(1)
        reset_rock(1)
    if collide_check(2):
        rock_sound.play()
        speed2 = max(min_speed, speed2 - rock_penalty)
        if heart_on:
            lose_heart(2)
        reset_rock(2)
    #Ăn năng lượng -> tăng tốc 1 lần, ẩn năng lượng đi và phát tiếng năng lượng
    if collide_check(3):
        power_sound.play()
        speed1 += power_bonus
        hide_power(1)
    if collide_check(4):
        power_sound.play()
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

def update_menu():
    #Kiểm tra nhấn chuột trái lên nút Chơi ngay để bắt đầu game
    global state
    mouse_pos = pygame.mouse.get_pos()
    mouse = pygame.mouse.get_pressed()
    if mouse[0]:
        if play_rect.collidepoint(mouse_pos):
            state = state_playing

def update_phao():
    #Pháo rơi từ trên xuống khi kết thúc, chạm đáy thì quay lại từ đầu
    for i in range(phao_count):
        yp[i] += phao_speed[i]
        if yp[i] > window_height:
            yp[i] = 0
            xp[i] = random.randint(0, phao_max_x)

def update_background():
    #Background, Phao & Sóng trôi, chỉ được gọi khi đang chơi
    global bg_x, phao_x, wave1_x, wave2_x
    bg_x -= 1
    if bg_x < -loop_width:
        bg_x = 0
    phao_x -= 1
    if phao_x < -loop_width:
        phao_x = 0
    wave1_x -= speed1
    wave2_x -= speed2
    #Mỗi làn tự reset riêng để không bị lệch nhịp
    if wave1_x < -loop_width:
        wave1_x = 0
    if wave2_x < -loop_width:
        wave2_x = 0
