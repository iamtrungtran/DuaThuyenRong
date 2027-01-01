import pygame
from settings import *

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption(caption)
thuyen_vang = pygame.image.load("Data/Yellow.png")
pygame.display.set_icon(thuyen_vang)
background = pygame.image.load("Data/HoTay.jpg")
phao = pygame.image.load("Data/Phao.png")
player_1 = pygame.transform.scale(thuyen_vang, boat_size)
player_2 = pygame.transform.scale(pygame.image.load("Data/Green.png"), boat_size)
wave_img = pygame.image.load("Data/water.png")
rock1 = rock2 = pygame.transform.scale(pygame.image.load("Data/rocks.svg"), rock_size)
power = pygame.transform.scale(pygame.image.load("Data/NangLuong.svg"), power_size)
#Heart
heart = pygame.transform.smoothscale(pygame.image.load("Data/Setting/heart.png").convert_alpha(), heart_size)
#Chữ tên thuyền
font = pygame.font.SysFont("arial", font_size, bold=True)
#Thanh trạng thái
bar = pygame.transform.scale(pygame.image.load("Data/bar.png"), bar_size)
yellow_ball = pygame.transform.scale(pygame.image.load("Data/yellow_ball.png"), ball_size)
green_ball = pygame.transform.scale(pygame.image.load("Data/green_ball.png"), ball_size)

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

