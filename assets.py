import math
import os
import sys
import pygame
from settings import *


def resource_path(relative_path):
    # Hỗ trợ tìm file tài nguyên khi chạy cả Python thường lẫn file .exe (PyInstaller)
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)


window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption(caption)
thuyen_vang = pygame.image.load(resource_path("Data/Yellow.png")).convert_alpha()
pygame.display.set_icon(thuyen_vang)

# Background Start & Buttons
bg1 = pygame.transform.scale(
    pygame.image.load(resource_path("Data/bg1.jpg")).convert(), (window_width, window_height)
)
play_bt = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/play.png")).convert_alpha(), play_btn_size
)
play_again_bt = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/play_again.png")).convert_alpha(), play_again_btn_size
)

# Pháo hoa lúc thắng
phao_list = [
    pygame.image.load(resource_path(f"Data/phao{i}.png")).convert_alpha() for i in range(1, 8)
]

# Main game
background = pygame.image.load(resource_path("Data/HoTay.jpg")).convert()
phao = pygame.image.load(resource_path("Data/Phao.png")).convert_alpha()
player_1 = pygame.transform.smoothscale(thuyen_vang, boat_size)
player_2 = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/Green.png")).convert_alpha(), boat_size
)
wave_img = pygame.image.load(resource_path("Data/water.png")).convert_alpha()
rock1 = rock2 = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/rocks.svg")).convert_alpha(), rock_size
)
power = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/NangLuong.svg")).convert_alpha(), power_size
)


def make_tinted_surface(surface, tint_color):
    # Tạo bản sao phủ màu (dùng cho nhấp nháy đỏ khi đâm đá)
    tinted = surface.copy()
    tinted.fill(tint_color, special_flags=pygame.BLEND_RGBA_MULT)
    overlay = surface.copy()
    overlay.fill((255, 60, 60, 0), special_flags=pygame.BLEND_RGBA_ADD)
    tinted.blit(overlay, (0, 0))
    return tinted


player_1_hit = make_tinted_surface(player_1, (255, 110, 110, 255))
player_2_hit = make_tinted_surface(player_2, (255, 110, 110, 255))

# Thanh trạng thái
bar = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/bar.png")).convert_alpha(), bar_size
)
yellow_ball = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/yellow_ball.png")).convert_alpha(), ball_size
)
green_ball = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/green_ball.png")).convert_alpha(), ball_size
)

# Font chữ (ưu tiên Segoe UI Bold / Tahoma Bold để hiển thị chuẩn 100% dấu Tiếng Việt)
def _load_vn_font(size, bold=True):
    win_fonts = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    candidates = (
        ["segoeuib.ttf", "tahomabd.ttf", "arialbd.ttf", "segoeui.ttf", "tahoma.ttf"]
        if bold
        else ["segoeui.ttf", "tahoma.ttf", "arial.ttf"]
    )
    for fname in candidates:
        fpath = os.path.join(win_fonts, fname)
        if os.path.exists(fpath):
            return pygame.font.Font(fpath, size)
    return pygame.font.SysFont("segoeui,tahoma", size, bold=bold)


font = _load_vn_font(font_size, bold=True)
small_font = _load_vn_font(16, bold=True)
ui_font = _load_vn_font(21, bold=True)
title_font = _load_vn_font(34, bold=True)
winner_font = _load_vn_font(winner_font_size, bold=True)
countdown_font = _load_vn_font(104, bold=True)
float_font = _load_vn_font(23, bold=True)

# Nhạc & Âm thanh
nhacnen = pygame.mixer.Sound(resource_path("Data/nhacnen.mp3"))
power_sound = pygame.mixer.Sound(resource_path("Data/power_sound.wav"))
rock_sound = pygame.mixer.Sound(resource_path("Data/rock_sound.wav"))
end_sound = pygame.mixer.Sound(resource_path("Data/end_sound.wav"))

# Heart
heart = pygame.transform.smoothscale(
    pygame.image.load(resource_path("Data/Setting/heart.png")).convert_alpha(), heart_size
)


def render_border_text(text, color, custom_font=None, b_size=border_size, b_color=border_color):
    # Vẽ chữ màu viền lệch ra 8 hướng, rồi vẽ chữ màu lên giữa
    use_font = custom_font if custom_font is not None else font
    text_img = use_font.render(text, True, color)
    border_img = use_font.render(text, True, b_color)
    w = text_img.get_width() + b_size * 2
    h = text_img.get_height() + b_size * 2
    surface = pygame.Surface((w, h), pygame.SRCALPHA)
    for dx in (-b_size, 0, b_size):
        for dy in (-b_size, 0, b_size):
            if dx != 0 or dy != 0:
                surface.blit(border_img, (b_size + dx, b_size + dy))
    surface.blit(text_img, (b_size, b_size))
    return surface


label1 = render_border_text("Yellow:", text1_color)
label2 = render_border_text("Green:", text2_color)
label2_ai = render_border_text("AI:", text2_color)


def _create_crown_surface():
    surf = pygame.Surface((22, 16), pygame.SRCALPHA)
    points = [(2, 14), (2, 5), (7, 9), (11, 2), (15, 9), (20, 5), (20, 14)]
    pygame.draw.polygon(surf, (255, 215, 0), points)
    pygame.draw.polygon(surf, (130, 80, 0), points, 2)
    pygame.draw.circle(surf, (255, 60, 60), (11, 11), 2)
    return surf


def _create_shield_surface():
    # Đài sen / Khiên bảo vệ vẽ bằng Pygame
    w, h = shield_size
    cx, cy = w // 2, h // 2
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.circle(surf, (60, 235, 220, 75), (cx, cy), cx - 1)
    pygame.draw.circle(surf, (120, 255, 240, 220), (cx, cy), cx - 3, 2)
    # Cánh sen hồng-trắng ở giữa
    petals = [
        [(cx, cy - 13), (cx - 6, cy + 2), (cx, cy + 9), (cx + 6, cy + 2)],
        [(cx - 12, cy - 5), (cx - 10, cy + 7), (cx, cy + 10), (cx - 3, cy - 1)],
        [(cx + 12, cy - 5), (cx + 10, cy + 7), (cx, cy + 10), (cx + 3, cy - 1)],
    ]
    for p in petals:
        pygame.draw.polygon(surf, (255, 160, 200), p)
        pygame.draw.polygon(surf, (255, 230, 245), p, 1)
    pygame.draw.circle(surf, (255, 230, 100), (cx, cy + 2), 3)
    return surf


def _create_whirlpool_surface():
    # Xoáy nước nhiều vòng xoắn ốc để xoay mượt
    w, h = whirlpool_size
    cx, cy = w // 2, h // 2
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.circle(surf, (20, 95, 165, 130), (cx, cy), cx - 2)
    pygame.draw.circle(surf, (10, 55, 110, 180), (cx, cy), cx // 2)
    for arm in range(3):
        base_angle = arm * (2 * math.pi / 3)
        pts = []
        for step in range(4, 24):
            r = step * (cx - 4) / 24.0
            a = base_angle + step * 0.28
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        if len(pts) > 1:
            pygame.draw.lines(surf, (190, 240, 255, 230), False, pts, 3)
    pygame.draw.circle(surf, (8, 35, 75, 230), (cx, cy), 6)
    return surf


def _create_warning_surface():
    # Biển cảnh báo (!) màu đỏ - vàng
    w, h = warning_size
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    tri = [(w // 2, 2), (w - 3, h - 4), (3, h - 4)]
    pygame.draw.polygon(surf, (255, 210, 0), tri)
    pygame.draw.polygon(surf, (220, 30, 30), tri, 3)
    excl = ui_font.render("!", True, (200, 20, 20))
    surf.blit(excl, excl.get_rect(center=(w // 2, h // 2 + 4)))
    return surf


crown_img = _create_crown_surface()
shield_img = _create_shield_surface()
whirlpool_img = _create_whirlpool_surface()
warning_img = _create_warning_surface()
