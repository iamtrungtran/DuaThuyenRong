# Cấu hình chung cho game Đua thuyền rồng

#Window
window_width = 900
window_height = 686
caption = "Đua thuyền rồng"
fps = 60

#Kích thước các đối tượng
boat_size = (120, 50)
rock_size = (60, 30)
power_size = (40, 40)

#Giới hạn di chuyển của thuyền
player_step = 5
player1_start_y = 250
player2_start_y = 500
player1_min_y = 130
player1_max_y = 345
player2_min_y = 395
player2_max_y = 610

#Vùng xuất hiện của đá & năng lượng
lane1_min_y = 130
lane1_max_y = 350
lane2_min_y = 430
lane2_max_y = 620

#Tốc độ
start_speed = 5
min_speed = 1
rock_penalty = 1
power_bonus = 3

#Tim
heart_on = False        # Tạm tắt tim để test về đích, đổi thành True để bật lại
start_heart = 3
heart_size = (24, 22)   # Kích thước 1 tim
heart_gap = 4           # Khoảng cách giữa các tim
label_x = 10            # Vị trí chữ "Yellow:" / "Green:"
heart_x = 90            # Vị trí bắt đầu vẽ tim (sau chữ)
heart1_y = 10           # Hàng tim thuyền vàng
heart2_y = 40           # Hàng tim thuyền xanh
font_size = 22
text1_color = (255, 215, 0)     # Màu chữ thuyền vàng
text2_color = (50, 205, 50)     # Màu chữ thuyền xanh
border_color = (0, 0, 0)        # Màu viền chữ
border_size = 1                 # Độ dày viền chữ

#Năng lượng
power_out_x = -50       # Ra khỏi màn hình thì bắt đầu đếm
power_hide_x = -100     # Vị trí ẩn sau khi thuyền ăn được năng lượng
power_respawn = 360     # Số frame chờ trước khi xuất hiện lại (6 giây ở 60 FPS)

#Trạng thái game
state_menu = 0          # Màn hình bắt đầu
state_playing = 1       # Đang chơi
state_end = 2           # Kết thúc (hết tim hoặc về đích)

#Màn hình bắt đầu
play_btn_pos = (340, 380)
play_btn_size = (230, 100)

#Pháo hoa lúc thắng
phao_count = 14         # Số lượng pháo rơi cùng lúc
phao_min_speed = 3
phao_max_speed = 6
phao_max_x = window_width - 40

#Thông báo kết thúc & Âm thanh
winner_font_size = 80
winner_pos = (200, 250)
draw_color = (255, 255, 255)
music_volume = 0.3

#Thanh tiến độ
bar_x = 250
bar_y = 0
bar_size = (400, 50)
ball_size = (25, 25)
green_ball_y = 5
yellow_ball_y = 50
progress_rate = 0.01    # Mỗi frame bóng tiến thêm 1% tốc độ thuyền
finish_x = bar_x + bar_size[0] - ball_size[0]   # Vạch đích: bóng chạm cột cờ cuối thanh

#Background, Phao & Sóng
loop_width = 1022
phao_width = 1023
wave1_y = 130
wave2_y = 400
