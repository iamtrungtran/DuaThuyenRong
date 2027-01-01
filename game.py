import math
import pygame
import entities
from settings import *
from assets import *

# Surface phụ để rung màn hình mượt mà không làm rung HUD
world_surface = pygame.Surface((window_width, window_height))
_cursor_is_hand = False


def _set_cursor_hand(is_hand):
    global _cursor_is_hand
    if is_hand != _cursor_is_hand:
        _cursor_is_hand = is_hand
        pygame.mouse.set_cursor(
            pygame.SYSTEM_CURSOR_HAND if is_hand else pygame.SYSTEM_CURSOR_ARROW
        )


def draw_button_img(img, rect, mouse_pos):
    hovered = rect.collidepoint(mouse_pos)
    if hovered:
        new_w = int(rect.width * hover_scale)
        new_h = int(rect.height * hover_scale)
        scaled = pygame.transform.smoothscale(img, (new_w, new_h))
        scaled_rect = scaled.get_rect(center=rect.center)
        window.blit(scaled, scaled_rect)
    else:
        window.blit(img, rect)
    return hovered


def draw_pill_button(
    rect,
    text,
    mouse_pos,
    active=False,
    fill=(28, 46, 74),
    active_fill=(215, 155, 20),
    border=(230, 235, 245),
    text_font=None,
):
    hovered = rect.collidepoint(mouse_pos)
    draw_rect = rect.copy()
    if hovered:
        draw_rect = rect.inflate(
            int(rect.width * (hover_scale - 1.0)),
            int(rect.height * (hover_scale - 1.0)),
        )

    bg_col = active_fill if active else fill
    if hovered and not active:
        bg_col = (min(255, bg_col[0] + 22), min(255, bg_col[1] + 25), min(255, bg_col[2] + 30))

    pygame.draw.rect(window, bg_col, draw_rect, border_radius=12)
    pygame.draw.rect(
        window,
        panel_border_color if (active or hovered) else border,
        draw_rect,
        width=2,
        border_radius=12,
    )
    use_font = text_font if text_font is not None else ui_font
    txt_col = (20, 20, 20) if active else (255, 255, 255)
    txt_surf = use_font.render(text, True, txt_col)
    window.blit(txt_surf, txt_surf.get_rect(center=draw_rect.center))
    return hovered


def handle_event(event):
    if event.type == pygame.KEYDOWN:
        if entities.state == state_playing and event.key in (pygame.K_ESCAPE, pygame.K_p):
            entities.state = state_pause
        elif entities.state == state_pause and event.key in (pygame.K_ESCAPE, pygame.K_p):
            entities.state = state_playing
        elif entities.state == state_end and event.key in (pygame.K_SPACE, pygame.K_RETURN):
            entities.start_new_race()
        elif entities.state == state_menu and event.key in (pygame.K_SPACE, pygame.K_RETURN):
            entities.start_new_race()

    elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        pos = event.pos
        if entities.state == state_menu:
            if entities.play_rect.collidepoint(pos):
                entities.start_new_race()
            elif entities.mode_2p_rect.collidepoint(pos):
                entities.game_mode = mode_2p
            elif entities.mode_1p_rect.collidepoint(pos):
                entities.game_mode = mode_1p
            elif entities.game_mode == mode_1p:
                for idx, rect in enumerate(entities.diff_rects):
                    if rect.collidepoint(pos):
                        entities.ai_difficulty = idx

        elif entities.state == state_pause:
            if entities.pause_resume_rect.collidepoint(pos):
                entities.state = state_playing
            elif entities.pause_replay_rect.collidepoint(pos):
                entities.start_new_race()
            elif entities.pause_menu_rect.collidepoint(pos):
                entities.reset_game()
                entities.state = state_menu

        elif entities.state == state_end:
            if entities.play_again_rect.collidepoint(pos):
                entities.start_new_race()
            elif entities.end_menu_rect.collidepoint(pos):
                entities.reset_game()
                entities.state = state_menu


def draw_menu(mouse_pos):
    window.blit(bg1, (0, 0))
    hovered = draw_button_img(play_bt, entities.play_rect, mouse_pos)

    # Khung chọn chế độ chơi đặt gọn ở khoảng trống bên phải hình nền
    panel = entities.mode_panel_rect
    panel_surf = pygame.Surface(panel.size, pygame.SRCALPHA)
    pygame.draw.rect(panel_surf, (10, 68, 36, 210), panel_surf.get_rect(), border_radius=16)
    pygame.draw.rect(panel_surf, panel_border_color, panel_surf.get_rect(), width=2, border_radius=16)
    window.blit(panel_surf, panel.topleft)

    header = small_font.render("CHẾ ĐỘ CHƠI", True, (255, 225, 90))
    window.blit(header, header.get_rect(center=(panel.centerx, panel.top + 24)))

    hovered |= draw_pill_button(
        entities.mode_2p_rect,
        "2 Người chơi",
        mouse_pos,
        active=(entities.game_mode == mode_2p),
        fill=(18, 92, 52),
        text_font=small_font,
    )
    hovered |= draw_pill_button(
        entities.mode_1p_rect,
        "1P vs Bot AI",
        mouse_pos,
        active=(entities.game_mode == mode_1p),
        fill=(18, 92, 52),
        text_font=small_font,
    )

    if entities.game_mode == mode_1p:
        for idx, rect in enumerate(entities.diff_rects):
            hovered |= draw_pill_button(
                rect,
                ai_profiles[idx]["name"],
                mouse_pos,
                active=(entities.ai_difficulty == idx),
                fill=(18, 92, 52),
                text_font=small_font,
            )
    else:
        tip = small_font.render("P1: W/S  •  P2: ↑/↓", True, (215, 245, 225))
        window.blit(tip, tip.get_rect(center=(panel.centerx, panel.bottom - 24)))

    return hovered


def draw_background(target):
    target.blit(background, (entities.bg_x, 0))
    target.blit(phao, (entities.phao_x, 0))
    target.blit(phao, (entities.phao_x + phao_width, 0))


def draw_wave(target):
    target.blit(wave_img, (entities.wave1_x, wave1_y))
    target.blit(wave_img, (entities.wave2_x, wave2_y))


def draw_whirlpools(target):
    rot_whirl = pygame.transform.rotate(whirlpool_img, entities.whirl_angle)
    for wx, wy in ((entities.whirl1_x, entities.whirl1_y), (entities.whirl2_x, entities.whirl2_y)):
        if wx >= whirlpool_out_x:
            cx = int(wx + whirlpool_size[0] / 2)
            cy = int(wy + whirlpool_size[1] / 2)
            # Vòng chỉ báo vùng hút mờ nhẹ
            ring_surf = pygame.Surface((whirlpool_pull_radius * 2, whirlpool_pull_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(
                ring_surf,
                (160, 225, 255, 38),
                (whirlpool_pull_radius, whirlpool_pull_radius),
                whirlpool_pull_radius,
                2,
            )
            target.blit(ring_surf, (cx - whirlpool_pull_radius, cy - whirlpool_pull_radius))
            target.blit(rot_whirl, rot_whirl.get_rect(center=(cx, cy)))


def draw_element(target):
    if entities.rock1_warn_timer == 0:
        target.blit(rock1, (entities.rock1_x, entities.rock1_y))
    if entities.rock2_warn_timer == 0:
        target.blit(rock2, (entities.rock2_x, entities.rock2_y))

    target.blit(power, (entities.power1_x, entities.power1_y))
    target.blit(power, (entities.power2_x, entities.power2_y))

    if entities.shield1_x >= shield_out_x:
        target.blit(shield_img, (entities.shield1_x, entities.shield1_y))
    if entities.shield2_x >= shield_out_x:
        target.blit(shield_img, (entities.shield2_x, entities.shield2_y))


def draw_warnings():
    # Hiện dấu (!) nhấp nháy ở mép phải khi tốc độ cao và đá sắp xuất hiện
    blink_on = (entities.frame_tick // 4) % 2 == 0
    if not blink_on:
        return
    if entities.rock1_warn_timer > 0:
        window.blit(warning_img, (window_width - warning_size[0] - 8, entities.rock1_y - 4))
    if entities.rock2_warn_timer > 0:
        window.blit(warning_img, (window_width - warning_size[0] - 8, entities.rock2_y - 4))


def draw_particles(target):
    for p in entities.particles:
        alpha = int(220 * (p["life"] / p["max_life"]))
        r = max(1, int(p["radius"] * (p["life"] / p["max_life"])))
        psurf = pygame.Surface((r * 2 + 2, r * 2 + 2), pygame.SRCALPHA)
        pygame.draw.circle(psurf, (*p["color"], alpha), (r + 1, r + 1), r)
        target.blit(psurf, (int(p["x"] - r), int(p["y"] - r)))


def _draw_single_boat(target, img, hit_img, y_pos, angle, hit_flash, boost_glow, shield_active, glow_color):
    cx = boat_size[0] // 2
    cy = int(y_pos + boat_size[1] // 2)

    # Hào quang khi ăn năng lượng
    if boost_glow > 0:
        alpha = int(140 * (boost_glow / boost_glow_frames))
        aura = pygame.Surface((boat_size[0] + 34, boat_size[1] + 28), pygame.SRCALPHA)
        pygame.draw.ellipse(aura, (*glow_color, alpha), aura.get_rect())
        target.blit(aura, aura.get_rect(center=(cx, cy)))

    # Chọn ảnh thường hay ảnh chớp đỏ khi đâm đá
    use_img = hit_img if (hit_flash > 0 and (hit_flash // 3) % 2 == 0) else img
    rotated = pygame.transform.rotate(use_img, angle)
    target.blit(rotated, rotated.get_rect(center=(cx, cy)))

    # Vòng Khiên sen bảo vệ quanh thuyền
    if shield_active:
        pulse = int(math.sin(entities.frame_tick * 0.18) * 3)
        sw = boat_size[0] + 20 + pulse
        sh = boat_size[1] + 18 + pulse
        shield_aura = pygame.Surface((sw, sh), pygame.SRCALPHA)
        pygame.draw.ellipse(shield_aura, (80, 245, 235, 55), shield_aura.get_rect())
        pygame.draw.ellipse(shield_aura, (140, 255, 245, 210), shield_aura.get_rect(), 3)
        target.blit(shield_aura, shield_aura.get_rect(center=(cx, cy)))


def draw_player(target):
    _draw_single_boat(
        target,
        player_1,
        player_1_hit,
        entities.y_player1,
        entities.angle1,
        entities.hit_flash1,
        entities.boost_glow1,
        entities.shield1_active,
        (255, 225, 70),
    )
    _draw_single_boat(
        target,
        player_2,
        player_2_hit,
        entities.y_player2,
        entities.angle2,
        entities.hit_flash2,
        entities.boost_glow2,
        entities.shield2_active,
        (100, 255, 130),
    )


def draw_floating_texts(target):
    for ft in entities.floating_texts:
        ratio = ft["timer"] / ft["max_timer"]
        surf = render_border_text(ft["text"], ft["color"], custom_font=float_font, b_size=2)
        surf.set_alpha(int(255 * ratio))
        target.blit(surf, (int(ft["x"]), int(ft["y"])))


def draw_hud():
    # Tên người chơi + Tim (nếu bật) + Chỉ số tốc độ mini
    window.blit(label1, (label_x, heart1_y))
    p2_label = label2_ai if entities.game_mode == mode_1p else label2
    window.blit(p2_label, (label_x, heart2_y))

    speed_x = heart_x
    if heart_on:
        for i in range(entities.heart1):
            window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart1_y))
        for i in range(entities.heart2):
            window.blit(heart, (heart_x + i * (heart_size[0] + heart_gap), heart2_y))
        speed_x = heart_x + start_heart * (heart_size[0] + heart_gap) + 8

    spd1_surf = render_border_text(f"x{entities.speed1}", text1_color, custom_font=small_font)
    spd2_surf = render_border_text(f"x{entities.speed2}", text2_color, custom_font=small_font)
    window.blit(spd1_surf, (speed_x, heart1_y + 3))
    window.blit(spd2_surf, (speed_x, heart2_y + 3))


def draw_bar():
    window.blit(bar, (bar_x, bar_y))

    # Nhấp nháy vùng cờ vạch đích khi 1 trong 2 thuyền vào 20% cuối đường đua
    final_x = bar_x + final_stretch_ratio * (finish_x - bar_x)
    if entities.x_yellow_ball >= final_x or entities.x_green_ball >= final_x:
        if (entities.frame_tick // 8) % 2 == 0:
            glow = pygame.Surface((46, bar_size[1] + 10), pygame.SRCALPHA)
            pygame.draw.ellipse(glow, (255, 230, 80, 120), glow.get_rect())
            window.blit(glow, (finish_x - 6, bar_y - 2))

    # Vẽ viền phát sáng & vương miện cho quả bóng đang dẫn đầu
    leader = 0
    if entities.x_yellow_ball > entities.x_green_ball + 2:
        leader = 1
    elif entities.x_green_ball > entities.x_yellow_ball + 2:
        leader = 2

    if leader == 1:
        cx = int(entities.x_yellow_ball + ball_size[0] / 2)
        cy = int(yellow_ball_y + ball_size[1] / 2)
        pygame.draw.circle(window, (255, 235, 90), (cx, cy), ball_size[0] // 2 + 4, 3)
        window.blit(crown_img, (cx - crown_img.get_width() // 2, yellow_ball_y - 14))
    elif leader == 2:
        cx = int(entities.x_green_ball + ball_size[0] / 2)
        cy = int(green_ball_y + ball_size[1] / 2)
        pygame.draw.circle(window, (120, 255, 140), (cx, cy), ball_size[0] // 2 + 4, 3)
        window.blit(crown_img, (cx - crown_img.get_width() // 2, max(0, green_ball_y - 10)))

    window.blit(green_ball, (entities.x_green_ball, green_ball_y))
    window.blit(yellow_ball, (entities.x_yellow_ball, yellow_ball_y))


def draw_countdown():
    text, progress = entities.get_countdown_text()
    color = (255, 230, 60) if text != "ĐUA!" else (80, 255, 120)
    base = render_border_text(text, color, custom_font=countdown_font, b_size=4)
    # Hiệu ứng phóng to nhẹ rồi thu gọn về 1.0
    scale = 1.25 - 0.25 * min(1.0, progress * 1.6)
    scaled = pygame.transform.smoothscale(
        base, (int(base.get_width() * scale), int(base.get_height() * scale))
    )
    window.blit(scaled, scaled.get_rect(center=(window_width // 2, window_height // 2)))


def draw_pause(mouse_pos):
    overlay = pygame.Surface((window_width, window_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, overlay_alpha))
    window.blit(overlay, (0, 0))

    panel = pygame.Rect(window_width // 2 - 170, 190, 340, 315)
    panel_surf = pygame.Surface(panel.size, pygame.SRCALPHA)
    pygame.draw.rect(panel_surf, panel_bg_color, panel_surf.get_rect(), border_radius=18)
    pygame.draw.rect(panel_surf, panel_border_color, panel_surf.get_rect(), width=3, border_radius=18)
    window.blit(panel_surf, panel.topleft)

    title = render_border_text("TẠM DỪNG", (255, 220, 70), custom_font=title_font, b_size=2)
    window.blit(title, title.get_rect(center=(window_width // 2, 240)))

    hovered = draw_pill_button(entities.pause_resume_rect, "Tiếp tục (Esc)", mouse_pos)
    hovered |= draw_pill_button(entities.pause_replay_rect, "Chơi lại", mouse_pos)
    hovered |= draw_pill_button(entities.pause_menu_rect, "Về Menu", mouse_pos)
    return hovered


def draw_phao():
    for i in range(phao_count):
        img = phao_list[i % len(phao_list)]
        window.blit(img, (entities.xp[i], entities.yp[i]))


def draw_winner(mouse_pos):
    # Lớp nền mờ bán trong suốt
    overlay = pygame.Surface((window_width, window_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, overlay_alpha))
    window.blit(overlay, (0, 0))

    draw_phao()

    # Tiêu đề thắng/hòa căn giữa tự động
    p2_name = "BOT AI" if entities.game_mode == mode_1p else "GREEN"
    if entities.lose1 and entities.lose2:
        msg, col = "HÒA NHAU!", draw_color
    elif entities.lose1:
        msg, col = f"{p2_name} THẮNG!", text2_color
    elif entities.lose2:
        msg, col = "YELLOW THẮNG!", text1_color
    elif entities.win1 and entities.win2:
        msg, col = "HÒA NHAU!", draw_color
    elif entities.win1:
        msg, col = "YELLOW THẮNG!", text1_color
    else:
        msg, col = f"{p2_name} THẮNG!", text2_color

    title_surf = render_border_text(msg, col, custom_font=winner_font, b_size=3)
    window.blit(title_surf, title_surf.get_rect(center=(window_width // 2, 130)))

    # Bảng thống kê cuối ván
    card = pygame.Rect(window_width // 2 - 250, 200, 500, 235)
    card_surf = pygame.Surface(card.size, pygame.SRCALPHA)
    pygame.draw.rect(card_surf, panel_bg_color, card_surf.get_rect(), border_radius=16)
    pygame.draw.rect(card_surf, panel_border_color, card_surf.get_rect(), width=2, border_radius=16)
    window.blit(card_surf, card.topleft)

    header_y = card.top + 28
    h_stat = ui_font.render("THỐNG KÊ VÁN ĐẤU", True, (235, 240, 250))
    h_p1 = ui_font.render("Yellow", True, text1_color)
    p2_header = "Bot AI" if entities.game_mode == mode_1p else "Green"
    h_p2 = ui_font.render(p2_header, True, text2_color)
    window.blit(h_stat, (card.left + 24, header_y))
    window.blit(h_p1, h_p1.get_rect(center=(card.left + 325, header_y + 12)))
    window.blit(h_p2, h_p2.get_rect(center=(card.left + 430, header_y + 12)))

    pygame.draw.line(
        window, (90, 115, 150), (card.left + 20, header_y + 34), (card.right - 20, header_y + 34), 2
    )

    rows = [
        ("Tốc độ tối đa", str(entities.max_speed1), str(entities.max_speed2)),
        ("Số đá đã đâm", str(entities.rocks_hit1), str(entities.rocks_hit2)),
        ("Năng lượng đã ăn", str(entities.powers_taken1), str(entities.powers_taken2)),
    ]
    for idx, (label, v1, v2) in enumerate(rows):
        ry = header_y + 56 + idx * 46
        window.blit(ui_font.render(label, True, (220, 230, 245)), (card.left + 24, ry))
        s1 = ui_font.render(v1, True, text1_color)
        s2 = ui_font.render(v2, True, text2_color)
        window.blit(s1, s1.get_rect(center=(card.left + 325, ry + 12)))
        window.blit(s2, s2.get_rect(center=(card.left + 430, ry + 12)))

    # Nút Chơi lại & Về Menu
    hovered = draw_button_img(play_again_bt, entities.play_again_rect, mouse_pos)
    hovered |= draw_pill_button(entities.end_menu_rect, "Về Menu", mouse_pos, text_font=small_font)

    hint = small_font.render("Mẹo: Nhấn Space / Enter để chơi lại nhanh", True, (215, 225, 240))
    window.blit(hint, hint.get_rect(center=(window_width // 2, 628)))
    return hovered


def update():
    if entities.state == state_menu:
        return
    if entities.state == state_pause:
        return
    if entities.state == state_countdown:
        entities.update_effects()
        entities.update_background(idle=True)
        entities.update_countdown()
        return
    if entities.state == state_end:
        entities.update_effects()
        entities.update_phao()
        return

    key = pygame.key.get_pressed()
    entities.move_player(key)
    entities.update_rock()
    entities.update_power()
    entities.update_shield()
    entities.update_whirlpool()
    entities.update_collide()
    entities.update_progress()
    entities.update_background()
    entities.spawn_wake_particles()
    entities.update_effects()


def draw():
    mouse_pos = pygame.mouse.get_pos()
    any_hovered = False

    if entities.state == state_menu:
        any_hovered = draw_menu(mouse_pos)
        _set_cursor_hand(any_hovered)
        return

    # Vẽ toàn bộ thế giới vào world_surface để hỗ trợ rung màn hình sạch sẽ
    draw_background(world_surface)
    draw_wave(world_surface)
    draw_whirlpools(world_surface)
    draw_element(world_surface)
    draw_particles(world_surface)
    draw_player(world_surface)
    draw_floating_texts(world_surface)

    window.fill((0, 0, 0))
    window.blit(world_surface, entities.shake_offset)

    draw_hud()
    draw_bar()
    if entities.state == state_playing:
        draw_warnings()
    elif entities.state == state_countdown:
        draw_countdown()
    elif entities.state == state_pause:
        any_hovered = draw_pause(mouse_pos)
    elif entities.state == state_end:
        any_hovered = draw_winner(mouse_pos)

    _set_cursor_hand(any_hovered)


def play_music():
    nhacnen.set_volume(music_volume)
    nhacnen.play(-1)
