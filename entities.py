import math
import random
import pygame
from settings import *
from assets import rock_sound, power_sound, end_sound

# Trạng thái & Chế độ chơi
state = state_menu
game_mode = mode_2p
ai_difficulty = ai_medium
frame_tick = 0
countdown_timer = 0
end_sound_played = False

# Player
y_player1 = float(player1_start_y)
y_player2 = float(player2_start_y)
angle1 = 0.0
angle2 = 0.0
speed1 = speed2 = start_speed
heart1 = heart2 = start_heart
lose1 = lose2 = False
win1 = win2 = False

# Thống kê ván đấu
max_speed1 = max_speed2 = start_speed
rocks_hit1 = rocks_hit2 = 0
powers_taken1 = powers_taken2 = 0

# Bot AI
ai_timer = 0
ai_target_y = float(player2_start_y)

# Rock & Cảnh báo sớm (!)
rock1_x = rock2_x = float(window_width)
rock1_y = random.randint(lane1_min_y, lane1_max_y)
rock2_y = random.randint(lane2_min_y, lane2_max_y)
rock1_warn_timer = 0
rock2_warn_timer = 0

# Power
power1_x = power2_x = float(window_width)
power1_y = random.randint(lane1_min_y, lane1_max_y)
power2_y = random.randint(lane2_min_y, lane2_max_y)
count1 = count2 = 0

# Đài sen / Khiên bảo vệ
shield1_active = False
shield2_active = False
shield1_x = shield2_x = float(shield_hide_x)
shield1_y = random.randint(lane1_min_y, lane1_max_y)
shield2_y = random.randint(lane2_min_y, lane2_max_y)
shield1_count = shield2_count = shield_respawn // 2

# Xoáy nước
whirl1_x = whirl2_x = float(whirlpool_out_x - 20)
whirl1_y = random.randint(lane1_min_y, lane1_max_y - 20)
whirl2_y = random.randint(lane2_min_y, lane2_max_y - 20)
whirl1_count = whirl2_count = whirlpool_respawn // 2
whirl1_cooldown = whirl2_cooldown = 0
whirl_angle = 0.0

# Hiệu ứng (Game Feel)
shake_timer = 0
shake_offset = (0, 0)
hit_flash1 = 0
hit_flash2 = 0
boost_glow1 = 0
boost_glow2 = 0
floating_texts = []
particles = []

# Nút bấm UI
play_rect = pygame.Rect(*play_btn_pos, *play_btn_size)
mode_panel_rect = pygame.Rect(635, 225, 235, 200)
mode_2p_rect = pygame.Rect(655, 268, 195, 40)
mode_1p_rect = pygame.Rect(655, 318, 195, 40)
diff_rects = [
    pygame.Rect(655, 372, 60, 34),
    pygame.Rect(722, 372, 61, 34),
    pygame.Rect(790, 372, 60, 34),
]

pause_resume_rect = pygame.Rect(window_width // 2 - 110, 290, 220, 48)
pause_replay_rect = pygame.Rect(window_width // 2 - 110, 355, 220, 48)
pause_menu_rect = pygame.Rect(window_width // 2 - 110, 420, 220, 48)

play_again_rect = pygame.Rect(
    window_width // 2 - play_again_btn_size[0] // 2, 465, *play_again_btn_size
)
end_menu_rect = pygame.Rect(window_width // 2 - 90, 565, 180, 42)

# Pháo hoa
xp = [random.randint(0, phao_max_x) for _ in range(phao_count)]
yp = [random.randint(-window_height, 0) for _ in range(phao_count)]
phao_speed = [random.randint(phao_min_speed, phao_max_speed) for _ in range(phao_count)]

# Thanh tiến độ
x_yellow_ball = float(bar_x)
x_green_ball = float(bar_x)

# Background, Phao & Sóng
bg_x = 0.0
phao_x = 0.0
wave1_x = 0.0
wave2_x = 0.0


def reset_game():
    global y_player1, y_player2, angle1, angle2
    global speed1, speed2, heart1, heart2, lose1, lose2, win1, win2
    global max_speed1, max_speed2, rocks_hit1, rocks_hit2, powers_taken1, powers_taken2
    global ai_timer, ai_target_y, end_sound_played
    global rock1_x, rock1_y, rock2_x, rock2_y, rock1_warn_timer, rock2_warn_timer
    global power1_x, power1_y, power2_x, power2_y, count1, count2
    global shield1_active, shield2_active, shield1_x, shield1_y, shield2_x, shield2_y
    global shield1_count, shield2_count
    global whirl1_x, whirl1_y, whirl2_x, whirl2_y, whirl1_count, whirl2_count
    global whirl1_cooldown, whirl2_cooldown, whirl_angle
    global shake_timer, shake_offset, hit_flash1, hit_flash2, boost_glow1, boost_glow2
    global floating_texts, particles
    global x_yellow_ball, x_green_ball, bg_x, phao_x, wave1_x, wave2_x
    global xp, yp, phao_speed

    y_player1 = float(player1_start_y)
    y_player2 = float(player2_start_y)
    angle1 = 0.0
    angle2 = 0.0
    speed1 = speed2 = start_speed
    heart1 = heart2 = start_heart
    lose1 = lose2 = False
    win1 = win2 = False

    max_speed1 = max_speed2 = start_speed
    rocks_hit1 = rocks_hit2 = 0
    powers_taken1 = powers_taken2 = 0

    ai_timer = 0
    ai_target_y = float(player2_start_y)
    end_sound_played = False

    rock1_x = rock2_x = float(window_width)
    rock1_y = random.randint(lane1_min_y, lane1_max_y)
    rock2_y = random.randint(lane2_min_y, lane2_max_y)
    rock1_warn_timer = 0
    rock2_warn_timer = 0

    power1_x = power2_x = float(window_width + 240)
    power1_y = random.randint(lane1_min_y, lane1_max_y)
    power2_y = random.randint(lane2_min_y, lane2_max_y)
    count1 = count2 = 0

    shield1_active = shield2_active = False
    shield1_x = shield2_x = float(shield_hide_x)
    shield1_y = random.randint(lane1_min_y, lane1_max_y)
    shield2_y = random.randint(lane2_min_y, lane2_max_y)
    shield1_count = shield2_count = shield_respawn // 2

    whirl1_x = whirl2_x = float(whirlpool_out_x - 20)
    whirl1_y = random.randint(lane1_min_y, lane1_max_y - 20)
    whirl2_y = random.randint(lane2_min_y, lane2_max_y - 20)
    whirl1_count = whirl2_count = whirlpool_respawn // 2
    whirl1_cooldown = whirl2_cooldown = 0
    whirl_angle = 0.0

    shake_timer = 0
    shake_offset = (0, 0)
    hit_flash1 = hit_flash2 = 0
    boost_glow1 = boost_glow2 = 0
    floating_texts = []
    particles = []

    x_yellow_ball = float(bar_x)
    x_green_ball = float(bar_x)
    bg_x = 0.0
    phao_x = 0.0
    wave1_x = 0.0
    wave2_x = 0.0

    xp = [random.randint(0, phao_max_x) for _ in range(phao_count)]
    yp = [random.randint(-window_height, 0) for _ in range(phao_count)]
    phao_speed = [random.randint(phao_min_speed, phao_max_speed) for _ in range(phao_count)]


def start_new_race():
    global state, countdown_timer
    reset_game()
    state = state_countdown
    countdown_timer = 0


def trigger_end():
    global state, end_sound_played
    state = state_end
    if not end_sound_played:
        end_sound.play()
        end_sound_played = True


def add_floating_text(text, color, x, y):
    floating_texts.append({
        "text": text,
        "color": color,
        "x": float(x),
        "y": float(y),
        "timer": float_text_frames,
        "max_timer": float_text_frames,
    })


def spawn_burst_particles(x, y, color, count=12):
    for _ in range(count):
        if len(particles) >= particle_max_count:
            break
        ang = random.uniform(0, math.tau)
        spd = random.uniform(1.5, 4.5)
        life = random.randint(14, 28)
        particles.append({
            "x": float(x),
            "y": float(y),
            "vx": math.cos(ang) * spd,
            "vy": math.sin(ang) * spd,
            "radius": random.uniform(2.5, 5.0),
            "color": color,
            "life": life,
            "max_life": life,
        })


def spawn_wake_particles():
    # Sinh bọt nước sau đuôi thuyền tỉ lệ theo tốc độ
    for y_pos, spd, glow in (
        (y_player1, speed1, boost_glow1),
        (y_player2, speed2, boost_glow2),
    ):
        chance = min(0.95, 0.25 + spd * 0.08)
        if random.random() < chance and len(particles) < particle_max_count:
            p_color = (255, 245, 160) if glow > 0 else (210, 242, 255)
            life = random.randint(12, 24)
            particles.append({
                "x": random.uniform(4, 18),
                "y": y_pos + boat_size[1] * 0.55 + random.uniform(-10, 10),
                "vx": -random.uniform(1.2, 2.2 + spd * 0.35),
                "vy": random.uniform(-0.8, 0.8),
                "radius": random.uniform(2.0, 3.5 + min(2.5, spd * 0.15)),
                "color": p_color,
                "life": life,
                "max_life": life,
            })


def update_effects():
    global frame_tick, shake_timer, shake_offset
    global hit_flash1, hit_flash2, boost_glow1, boost_glow2, whirl_angle

    frame_tick += 1
    whirl_angle = (whirl_angle + 6.0) % 360

    if shake_timer > 0:
        shake_timer -= 1
        shake_offset = (
            random.randint(-shake_intensity, shake_intensity),
            random.randint(-shake_intensity, shake_intensity),
        )
    else:
        shake_offset = (0, 0)

    if hit_flash1 > 0:
        hit_flash1 -= 1
    if hit_flash2 > 0:
        hit_flash2 -= 1
    if boost_glow1 > 0:
        boost_glow1 -= 1
    if boost_glow2 > 0:
        boost_glow2 -= 1

    # Cập nhật chữ nổi
    alive_texts = []
    for ft in floating_texts:
        ft["y"] -= 1.2
        ft["timer"] -= 1
        if ft["timer"] > 0:
            alive_texts.append(ft)
    floating_texts[:] = alive_texts

    # Cập nhật hạt bọt nước
    alive_particles = []
    for p in particles:
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        p["life"] -= 1
        if p["life"] > 0:
            alive_particles.append(p)
    particles[:] = alive_particles


def reset_rock(num):
    global rock1_x, rock1_y, rock2_x, rock2_y, rock1_warn_timer, rock2_warn_timer
    if num == 1:
        rock1_x = float(window_width)
        rock1_y = random.randint(lane1_min_y, lane1_max_y)
        rock1_warn_timer = warning_frames if speed1 >= warning_speed_threshold else 0
    elif num == 2:
        rock2_x = float(window_width)
        rock2_y = random.randint(lane2_min_y, lane2_max_y)
        rock2_warn_timer = warning_frames if speed2 >= warning_speed_threshold else 0


def reset_power(num):
    global power1_x, power1_y, power2_x, power2_y, count1, count2
    if num == 1:
        power1_x = float(window_width)
        power1_y = random.randint(lane1_min_y, lane1_max_y)
        count1 = 0
    elif num == 2:
        power2_x = float(window_width)
        power2_y = random.randint(lane2_min_y, lane2_max_y)
        count2 = 0


def hide_power(num):
    global power1_x, power2_x
    if num == 1:
        power1_x = float(power_hide_x)
    elif num == 2:
        power2_x = float(power_hide_x)


def reset_shield(num):
    global shield1_x, shield1_y, shield2_x, shield2_y, shield1_count, shield2_count
    if num == 1:
        shield1_x = float(window_width)
        shield1_y = random.randint(lane1_min_y, lane1_max_y)
        shield1_count = 0
    elif num == 2:
        shield2_x = float(window_width)
        shield2_y = random.randint(lane2_min_y, lane2_max_y)
        shield2_count = 0


def hide_shield(num):
    global shield1_x, shield2_x
    if num == 1:
        shield1_x = float(shield_hide_x)
    elif num == 2:
        shield2_x = float(shield_hide_x)


def reset_whirlpool(num):
    global whirl1_x, whirl1_y, whirl2_x, whirl2_y, whirl1_count, whirl2_count
    if num == 1:
        whirl1_x = float(window_width + 40)
        whirl1_y = random.randint(lane1_min_y, lane1_max_y - 20)
        whirl1_count = 0
    elif num == 2:
        whirl2_x = float(window_width + 40)
        whirl2_y = random.randint(lane2_min_y, lane2_max_y - 20)
        whirl2_count = 0


def collide_check(num):
    p1_rect = pygame.Rect(0, int(y_player1), *boat_size)
    p2_rect = pygame.Rect(0, int(y_player2), *boat_size)
    if num == 1:
        return rock1_warn_timer == 0 and p1_rect.colliderect(pygame.Rect(int(rock1_x), rock1_y, *rock_size))
    elif num == 2:
        return rock2_warn_timer == 0 and p2_rect.colliderect(pygame.Rect(int(rock2_x), rock2_y, *rock_size))
    elif num == 3:
        return p1_rect.colliderect(pygame.Rect(int(power1_x), power1_y, *power_size))
    elif num == 4:
        return p2_rect.colliderect(pygame.Rect(int(power2_x), power2_y, *power_size))
    elif num == 5:
        return p1_rect.colliderect(pygame.Rect(int(shield1_x), shield1_y, *shield_size))
    elif num == 6:
        return p2_rect.colliderect(pygame.Rect(int(shield2_x), shield2_y, *shield_size))
    return False


def _step_angle(current_angle, direction):
    target = direction * boat_max_angle
    if current_angle < target:
        return min(target, current_angle + boat_angle_step)
    elif current_angle > target:
        return max(target, current_angle - boat_angle_step)
    return current_angle


def move_ai():
    global y_player2, angle2, ai_timer, ai_target_y
    profile = ai_profiles[ai_difficulty]
    ai_timer += 1

    if ai_timer >= profile["delay"]:
        ai_timer = 0
        boat_cy = y_player2 + boat_size[1] / 2
        reaction_x = profile["reaction_x"]
        lane_mid = (player2_min_y + player2_max_y) / 2
        chosen_y = lane_mid

        # Kiểm tra nguy hiểm: đá hoặc xoáy nước phía trước
        rock_danger = (
            rock2_warn_timer == 0
            and -10 < rock2_x < reaction_x
            and abs((rock2_y + rock_size[1] / 2) - boat_cy) < 55
        )
        whirl_danger = (
            -10 < whirl2_x < reaction_x
            and abs((whirl2_y + whirlpool_size[1] / 2) - boat_cy) < 75
        )

        if rock_danger:
            hazard_cy = rock2_y + rock_size[1] / 2
            # Chọn phía làn có khoảng trống rộng hơn
            if hazard_cy - player2_min_y > player2_max_y - hazard_cy:
                chosen_y = max(player2_min_y, rock2_y - boat_size[1] - 25)
            else:
                chosen_y = min(player2_max_y, rock2_y + rock_size[1] + 25)
        elif whirl_danger:
            hazard_cy = whirl2_y + whirlpool_size[1] / 2
            if hazard_cy - player2_min_y > player2_max_y - hazard_cy:
                chosen_y = max(player2_min_y, whirl2_y - boat_size[1] - 35)
            else:
                chosen_y = min(player2_max_y, whirl2_y + whirlpool_size[1] + 35)
        elif profile["chase_items"]:
            # Ưu tiên ăn năng lượng hoặc khiên nếu không có đá cản đường
            if 10 < power2_x < reaction_x + 140:
                chosen_y = power2_y - (boat_size[1] - power_size[1]) / 2
            elif not shield2_active and 10 < shield2_x < reaction_x + 140:
                chosen_y = shield2_y - (boat_size[1] - shield_size[1]) / 2

        err = profile["aim_error"]
        chosen_y += random.uniform(-err, err)
        ai_target_y = max(player2_min_y, min(player2_max_y, chosen_y))

    dir2 = 0
    if y_player2 > ai_target_y + player_step:
        y_player2 = max(player2_min_y, y_player2 - player_step)
        dir2 = 1
    elif y_player2 < ai_target_y - player_step:
        y_player2 = min(player2_max_y, y_player2 + player_step)
        dir2 = -1
    angle2 = _step_angle(angle2, dir2)


def move_player(key):
    global y_player1, y_player2, angle1, angle2

    # Player 1 (W/S)
    dir1 = 0
    if key[pygame.K_w] and y_player1 > player1_min_y:
        y_player1 = max(player1_min_y, y_player1 - player_step)
        dir1 = 1
    elif key[pygame.K_s] and y_player1 < player1_max_y:
        y_player1 = min(player1_max_y, y_player1 + player_step)
        dir1 = -1
    angle1 = _step_angle(angle1, dir1)

    # Player 2 (↑/↓ hoặc Bot AI)
    if game_mode == mode_1p:
        move_ai()
    else:
        dir2 = 0
        if key[pygame.K_UP] and y_player2 > player2_min_y:
            y_player2 = max(player2_min_y, y_player2 - player_step)
            dir2 = 1
        elif key[pygame.K_DOWN] and y_player2 < player2_max_y:
            y_player2 = min(player2_max_y, y_player2 + player_step)
            dir2 = -1
        angle2 = _step_angle(angle2, dir2)


def lose_heart(num):
    global heart1, heart2, lose1, lose2
    if num == 1:
        heart1 -= 1
        if heart1 <= 0:
            lose1 = True
    elif num == 2:
        heart2 -= 1
        if heart2 <= 0:
            lose2 = True
    if lose1 or lose2:
        trigger_end()


def update_collide():
    global speed1, speed2, max_speed1, max_speed2
    global rocks_hit1, rocks_hit2, powers_taken1, powers_taken2
    global shake_timer, hit_flash1, hit_flash2, boost_glow1, boost_glow2
    global shield1_active, shield2_active

    # Đâm đá - Player 1
    if collide_check(1):
        if shield1_active:
            shield1_active = False
            power_sound.play()
            spawn_burst_particles(80, y_player1 + 25, (110, 255, 240), 16)
            add_floating_text("CHẶN!", (110, 255, 240), 75, y_player1)
        else:
            rock_sound.play()
            speed1 = max(min_speed, speed1 - rock_penalty)
            rocks_hit1 += 1
            shake_timer = shake_duration
            hit_flash1 = hit_flash_frames
            spawn_burst_particles(80, y_player1 + 25, (255, 100, 80), 12)
            add_floating_text(f"-{rock_penalty}", (255, 80, 80), 75, y_player1)
            if heart_on:
                lose_heart(1)
        reset_rock(1)

    # Đâm đá - Player 2
    if collide_check(2):
        if shield2_active:
            shield2_active = False
            power_sound.play()
            spawn_burst_particles(80, y_player2 + 25, (110, 255, 240), 16)
            add_floating_text("CHẶN!", (110, 255, 240), 75, y_player2)
        else:
            rock_sound.play()
            speed2 = max(min_speed, speed2 - rock_penalty)
            rocks_hit2 += 1
            shake_timer = shake_duration
            hit_flash2 = hit_flash_frames
            spawn_burst_particles(80, y_player2 + 25, (255, 100, 80), 12)
            add_floating_text(f"-{rock_penalty}", (255, 80, 80), 75, y_player2)
            if heart_on:
                lose_heart(2)
        reset_rock(2)

    # Ăn năng lượng - Player 1
    if collide_check(3):
        power_sound.play()
        speed1 += power_bonus
        max_speed1 = max(max_speed1, speed1)
        powers_taken1 += 1
        boost_glow1 = boost_glow_frames
        spawn_burst_particles(80, y_player1 + 25, (255, 230, 80), 14)
        add_floating_text(f"+{power_bonus}", (255, 230, 60), 75, y_player1)
        hide_power(1)

    # Ăn năng lượng - Player 2
    if collide_check(4):
        power_sound.play()
        speed2 += power_bonus
        max_speed2 = max(max_speed2, speed2)
        powers_taken2 += 1
        boost_glow2 = boost_glow_frames
        spawn_burst_particles(80, y_player2 + 25, (120, 255, 120), 14)
        add_floating_text(f"+{power_bonus}", (120, 255, 120), 75, y_player2)
        hide_power(2)

    # Ăn Khiên sen - Player 1
    if collide_check(5):
        power_sound.play()
        shield1_active = True
        spawn_burst_particles(80, y_player1 + 25, (110, 255, 240), 14)
        add_floating_text("KHIÊN!", (110, 255, 240), 75, y_player1)
        hide_shield(1)

    # Ăn Khiên sen - Player 2
    if collide_check(6):
        power_sound.play()
        shield2_active = True
        spawn_burst_particles(80, y_player2 + 25, (110, 255, 240), 14)
        add_floating_text("KHIÊN!", (110, 255, 240), 75, y_player2)
        hide_shield(2)


def update_rock():
    global rock1_x, rock2_x, rock1_warn_timer, rock2_warn_timer

    if rock1_warn_timer > 0:
        rock1_warn_timer -= 1
    else:
        rock1_x -= speed1
        if rock1_x < -rock_size[0]:
            reset_rock(1)

    if rock2_warn_timer > 0:
        rock2_warn_timer -= 1
    else:
        rock2_x -= speed2
        if rock2_x < -rock_size[0]:
            reset_rock(2)


def update_power():
    global power1_x, power2_x, count1, count2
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


def update_shield():
    global shield1_x, shield2_x, shield1_count, shield2_count
    if shield1_x >= shield_out_x:
        shield1_x -= speed1
    else:
        shield1_count += 1
        if shield1_count >= shield_respawn:
            reset_shield(1)

    if shield2_x >= shield_out_x:
        shield2_x -= speed2
    else:
        shield2_count += 1
        if shield2_count >= shield_respawn:
            reset_shield(2)


def update_whirlpool():
    global whirl1_x, whirl2_x, whirl1_count, whirl2_count
    global whirl1_cooldown, whirl2_cooldown
    global y_player1, y_player2, speed1, speed2, hit_flash1, hit_flash2, shake_timer

    if whirl1_cooldown > 0:
        whirl1_cooldown -= 1
    if whirl2_cooldown > 0:
        whirl2_cooldown -= 1

    # Làn 1
    if whirl1_x >= whirlpool_out_x:
        whirl1_x -= max(2.0, speed1 * 0.75)
        wcx = whirl1_x + whirlpool_size[0] / 2
        wcy = whirl1_y + whirlpool_size[1] / 2
        bcx = boat_size[0] / 2
        bcy = y_player1 + boat_size[1] / 2
        dist = math.hypot(wcx - bcx, wcy - bcy)
        if dist < whirlpool_pull_radius:
            dy = wcy - bcy
            if abs(dy) > 2:
                pull = whirlpool_pull_force * (1.0 - (dist / whirlpool_pull_radius) * 0.35)
                y_player1 += math.copysign(pull, dy)
                y_player1 = max(player1_min_y, min(player1_max_y, y_player1))
            if dist < whirlpool_core_radius and whirl1_cooldown == 0:
                rock_sound.play()
                speed1 = max(min_speed, speed1 - whirlpool_penalty)
                hit_flash1 = hit_flash_frames // 2
                shake_timer = shake_duration // 2
                whirl1_cooldown = whirlpool_hit_cooldown
                add_floating_text("XOÁY -1", (130, 210, 255), 75, y_player1)
    else:
        whirl1_count += 1
        if whirl1_count >= whirlpool_respawn:
            reset_whirlpool(1)

    # Làn 2
    if whirl2_x >= whirlpool_out_x:
        whirl2_x -= max(2.0, speed2 * 0.75)
        wcx = whirl2_x + whirlpool_size[0] / 2
        wcy = whirl2_y + whirlpool_size[1] / 2
        bcx = boat_size[0] / 2
        bcy = y_player2 + boat_size[1] / 2
        dist = math.hypot(wcx - bcx, wcy - bcy)
        if dist < whirlpool_pull_radius:
            dy = wcy - bcy
            if abs(dy) > 2:
                pull = whirlpool_pull_force * (1.0 - (dist / whirlpool_pull_radius) * 0.35)
                y_player2 += math.copysign(pull, dy)
                y_player2 = max(player2_min_y, min(player2_max_y, y_player2))
            if dist < whirlpool_core_radius and whirl2_cooldown == 0:
                rock_sound.play()
                speed2 = max(min_speed, speed2 - whirlpool_penalty)
                hit_flash2 = hit_flash_frames // 2
                shake_timer = shake_duration // 2
                whirl2_cooldown = whirlpool_hit_cooldown
                add_floating_text("XOÁY -1", (130, 210, 255), 75, y_player2)
    else:
        whirl2_count += 1
        if whirl2_count >= whirlpool_respawn:
            reset_whirlpool(2)


def update_progress():
    global x_yellow_ball, x_green_ball, win1, win2
    x_yellow_ball += speed1 * progress_rate
    x_green_ball += speed2 * progress_rate
    if x_yellow_ball >= finish_x:
        x_yellow_ball = float(finish_x)
        win1 = True
    if x_green_ball >= finish_x:
        x_green_ball = float(finish_x)
        win2 = True
    if win1 or win2:
        trigger_end()


def update_countdown():
    global countdown_timer, state
    countdown_timer += 1
    total_frames = countdown_step_frames * 3 + countdown_go_frames
    if countdown_timer >= total_frames:
        state = state_playing


def get_countdown_text():
    if countdown_timer < countdown_step_frames:
        return "3", (countdown_timer / countdown_step_frames)
    elif countdown_timer < countdown_step_frames * 2:
        return "2", ((countdown_timer - countdown_step_frames) / countdown_step_frames)
    elif countdown_timer < countdown_step_frames * 3:
        return "1", ((countdown_timer - countdown_step_frames * 2) / countdown_step_frames)
    else:
        return "ĐUA!", ((countdown_timer - countdown_step_frames * 3) / countdown_go_frames)


def update_phao():
    for i in range(phao_count):
        yp[i] += phao_speed[i]
        if yp[i] > window_height:
            yp[i] = 0
            xp[i] = random.randint(0, phao_max_x)


def update_background(idle=False):
    global bg_x, phao_x, wave1_x, wave2_x
    bg_x -= 1
    if bg_x < -loop_width:
        bg_x = 0.0
    phao_x -= 1
    if phao_x < -loop_width:
        phao_x = 0.0
    s1 = 2 if idle else speed1
    s2 = 2 if idle else speed2
    wave1_x -= s1
    wave2_x -= s2
    if wave1_x < -loop_width:
        wave1_x = 0.0
    if wave2_x < -loop_width:
        wave2_x = 0.0
