import os
import sys
import pygame
from settings import *

def resource_path(relative_path):
    #Hỗ trợ tìm file tài nguyên khi chạy cả Python thường lẫn file .exe (PyInstaller)
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption(caption)
thuyen_vang = pygame.image.load(resource_path("Data/Yellow.png"))
pygame.display.set_icon(thuyen_vang)

#Background Start
bg1 = pygame.transform.scale(pygame.image.load(resource_path("Data/bg1.jpg")), (window_width, window_height))
play_bt = pygame.transform.scale(pygame.image.load(resource_path("Data/play.png")), play_btn_size)

#Pháo hoa lúc thắng
phao_list = [pygame.image.load(resource_path(f"Data/phao{i}.png")) for i in range(1, 8)]

#Main game
background = pygame.image.load(resource_path("Data/HoTay.jpg"))
phao = pygame.image.load(resource_path("Data/Phao.png"))
player_1 = pygame.transform.scale(thuyen_vang, boat_size)
player_2 = pygame.transform.scale(pygame.image.load(resource_path("Data/Green.png")), boat_size)
wave_img = pygame.image.load(resource_path("Data/water.png"))
rock1 = rock2 = pygame.transform.scale(pygame.image.load(resource_path("Data/rocks.svg")), rock_size)
power = pygame.transform.scale(pygame.image.load(resource_path("Data/NangLuong.svg")), power_size)

#Thanh trạng thái
bar = pygame.transform.scale(pygame.image.load(resource_path("Data/bar.png")), bar_size)
yellow_ball = pygame.transform.scale(pygame.image.load(resource_path("Data/yellow_ball.png")), ball_size)
green_ball = pygame.transform.scale(pygame.image.load(resource_path("Data/green_ball.png")), ball_size)

#Win noti
winner = pygame.font.SysFont("Forte", winner_font_size, False)

#Nhạc
nhacnen = pygame.mixer.Sound(resource_path("Data/nhacnen.mp3"))
power_sound = pygame.mixer.Sound(resource_path("Data/power_sound.wav"))
rock_sound = pygame.mixer.Sound(resource_path("Data/rock_sound.wav"))

#Heart
font = pygame.font.SysFont("arial", font_size, bold=True)
heart = pygame.transform.smoothscale(pygame.image.load(resource_path("Data/Setting/heart.png")).convert_alpha(), heart_size)
def render_border_text(text, color):
    #Vẽ chữ màu đen lệch ra 8 hướng làm viền, rồi vẽ chữ màu lên giữa
    text_img = font.render(text, True, color)
    border_img = font.render(text, True, border_color)
    w = text_img.get_width() + border_size * 2
    h = text_img.get_height() + border_size * 2
    surface = pygame.Surface((w, h), pygame.SRCALPHA)
    for dx in (-border_size, 0, border_size):
        for dy in (-border_size, 0, border_size):
            if dx != 0 or dy != 0:
                surface.blit(border_img, (border_size + dx, border_size + dy))
    surface.blit(text_img, (border_size, border_size))
    return surface
label1 = render_border_text("Yellow:", text1_color)
label2 = render_border_text("Green:", text2_color)

