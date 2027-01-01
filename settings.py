# Cấu hình chung cho game Đua thuyền rồng

# Window
window_width = 900
window_height = 686
caption = "Đua thuyền rồng"
fps = 60

# Kích thước các đối tượng
boat_size = (120, 50)
rock_size = (60, 30)
power_size = (40, 40)
shield_size = (42, 42)
whirlpool_size = (64, 64)
warning_size = (38, 38)

# Giới hạn di chuyển của thuyền
player_step = 5
player1_start_y = 250
player2_start_y = 500
player1_min_y = 130
player1_max_y = 345
player2_min_y = 395
player2_max_y = 610

# Vùng xuất hiện của đá, năng lượng, khiên & xoáy nước
lane1_min_y = 130
lane1_max_y = 350
lane2_min_y = 430
lane2_max_y = 620

# Tốc độ
start_speed = 5
min_speed = 1
rock_penalty = 1
power_bonus = 3

# Tim & HUD
heart_on = False        # Tạm tắt tim để test về đích, đổi thành True để bật lại
start_heart = 3
heart_size = (24, 22)   # Kích thước 1 tim
heart_gap = 4           # Khoảng cách giữa các tim
label_x = 10            # Vị trí chữ "Yellow:" / "Green:"
heart_x = 105           # Vị trí bắt đầu vẽ tim (sau chữ)
heart1_y = 10           # Hàng tim thuyền vàng
heart2_y = 40           # Hàng tim thuyền xanh
font_size = 20
text1_color = (255, 215, 0)     # Màu chữ thuyền vàng
text2_color = (50, 205, 50)     # Màu chữ thuyền xanh
border_color = (0, 0, 0)        # Màu viền chữ
border_size = 1                 # Độ dày viền chữ

# Năng lượng
power_out_x = -50       # Ra khỏi màn hình thì bắt đầu đếm
power_hide_x = -100     # Vị trí ẩn sau khi thuyền ăn được năng lượng
power_respawn = 360     # Số frame chờ trước khi xuất hiện lại (6 giây ở 60 FPS)

# Đài sen / Khiên bảo vệ
shield_out_x = -50
shield_hide_x = -120
shield_respawn = 720    # 12 giây ở 60 FPS

# Xoáy nước
whirlpool_out_x = -70
whirlpool_respawn = 420 # 7 giây ở 60 FPS
whirlpool_pull_radius = 125
whirlpool_pull_force = 2.6      # Nhỏ hơn player_step (5) để người chơi ghì phím thoát được
whirlpool_core_radius = 24
whirlpool_penalty = 1
whirlpool_hit_cooldown = 45

# Cảnh báo sớm (!) khi tốc độ cao
warning_speed_threshold = 10
warning_frames = 24     # 0.4 giây ở 60 FPS

# Trạng thái game
state_menu = 0          # Màn hình bắt đầu
state_playing = 1       # Đang chơi
state_end = 2           # Kết thúc (hết tim hoặc về đích)
state_countdown = 3     # Đếm ngược 3 - 2 - 1 - ĐUA!
state_pause = 4         # Tạm dừng

# Đếm ngược xuất phát
countdown_step_frames = 45  # Mỗi số 3, 2, 1 hiện 0.75s
countdown_go_frames = 35    # Chữ "ĐUA!" hiện ~0.6s

# Chế độ chơi & Bot AI
mode_2p = 0
mode_1p = 1
ai_easy = 0
ai_medium = 1
ai_hard = 2
ai_profiles = {
    ai_easy: {
        "name": "Dễ",
        "reaction_x": 260,
        "delay": 10,
        "aim_error": 28,
        "chase_items": False,
    },
    ai_medium: {
        "name": "Vừa",
        "reaction_x": 380,
        "delay": 5,
        "aim_error": 14,
        "chase_items": True,
    },
    ai_hard: {
        "name": "Khó",
        "reaction_x": 520,
        "delay": 1,
        "aim_error": 4,
        "chase_items": True,
    },
}

# Game Feel (Xoay thuyền, rung màn hình, chớp đỏ, hào quang, chữ nổi)
boat_max_angle = 6.0
boat_angle_step = 1.2
shake_duration = 10
shake_intensity = 5
hit_flash_frames = 24
boost_glow_frames = 30
float_text_frames = 36
particle_max_count = 140

# Màn hình bắt đầu & Nút bấm
play_btn_pos = (335, 380)
play_btn_size = (230, 100)
play_again_btn_size = (210, 84)
hover_scale = 1.05

# Pháo hoa lúc thắng
phao_count = 14         # Số lượng pháo rơi cùng lúc
phao_min_speed = 3
phao_max_speed = 6
phao_max_x = window_width - 40

# Thông báo kết thúc, Overlay & Âm thanh
winner_font_size = 64
draw_color = (255, 255, 255)
overlay_alpha = 155
panel_bg_color = (18, 28, 44, 225)
panel_border_color = (255, 215, 0)
music_volume = 0.3

# Thanh tiến độ
bar_x = 250
bar_y = 0
bar_size = (400, 50)
ball_size = (25, 25)
green_ball_y = 5
yellow_ball_y = 50
progress_rate = 0.01    # Mỗi frame bóng tiến thêm 1% tốc độ thuyền
finish_x = bar_x + bar_size[0] - ball_size[0]   # Vạch đích: bóng chạm cột cờ cuối thanh
final_stretch_ratio = 0.8                       # 20% cuối đường đua

# Background, Phao & Sóng
loop_width = 1022
phao_width = 1023
wave1_y = 130
wave2_y = 400
