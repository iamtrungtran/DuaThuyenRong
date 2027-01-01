# Đua Thuyền Rồng 🐉

Game đua thuyền rồng 2D cho 2 người chơi được xây dựng bằng **Python** và **Pygame**, lấy cảm hứng từ trò chơi đua thuyền kinh điển trên Windows.

## Tổng quan

Hai người chơi điều khiển thuyền rồng của mình trên mặt hồ Tây, né đá chướng ngại vật để không bị giảm tốc (hoặc mất tim khi bật chế độ tim) và ăn năng lượng để tăng tốc. Thuyền nào có bóng tiến độ chạm lá cờ vạch đích trước sẽ thắng.

## Cách chơi

- Nhấn nút **Chơi ngay** trên màn hình bắt đầu để vào ván.
- Né **đá** (giảm tốc độ, mất tim nếu bật `heart_on`) và ăn **năng lượng** (tăng tốc độ).

| Người chơi | Phím đi lên | Phím đi xuống |
|------------|-------------|----------------|
| Player 1 (Thuyền vàng) | `W` | `S` |
| Player 2 (Thuyền xanh lá) | `↑` | `↓` |

## Cài đặt

```bash
# Tạo môi trường ảo (tùy chọn)
python -m venv .venv
.venv\Scripts\activate

# Cài đặt thư viện
pip install pygame
```

## Chạy game

```bash
python main.py
```

## Cấu trúc dự án

```
DuaThuyenRong/
├── main.py          # Khởi động Pygame, bật nhạc nền, vòng lặp chính (60 FPS)
├── game.py          # Các hàm vẽ (menu, nền, sóng, vật thể, tim, thanh tiến độ, pháo hoa, chữ thắng) & điều phối update/draw
├── entities.py      # Toàn bộ trạng thái động (vị trí, tốc độ, tim, tiến độ, pháo hoa, state) & các hàm cập nhật logic
├── assets.py        # Tạo cửa sổ game, load hình ảnh, font chữ và âm thanh
├── settings.py      # Toàn bộ hằng số cấu hình (kích thước, tốc độ, màu sắc, trạng thái, vạch đích...)
└── Data/            # Tài nguyên hình ảnh, âm thanh, nhạc nền, giao diện cài đặt
```

### Sơ đồ liên kết giữa các file

```mermaid
flowchart TD
    main["main.py<br/>(Vòng lặp chính & FPS)"]
    game["game.py<br/>(Hàm vẽ & điều phối update/draw)"]
    entities["entities.py<br/>(Trạng thái động & hàm cập nhật)"]
    assets["assets.py<br/>(Cửa sổ, hình ảnh, font, âm thanh)"]
    settings["settings.py<br/>(Hằng số cấu hình)"]
    data["Data/<br/>(Ảnh & âm thanh)"]

    main --> game
    main --> settings
    game --> entities
    game --> assets
    game --> settings
    entities --> assets
    entities --> settings
    assets --> settings
    assets --> data
```

**Nguyên tắc hoạt động:**
- `settings.py` chỉ chứa hằng số (luật chơi, kích thước, màu sắc).
- `assets.py` chỉ load tài nguyên một lần khi khởi động.
- `entities.py` là nơi duy nhất thay đổi số liệu (toạ độ, tốc độ, tim, `state`).
- `game.py` chỉ đọc số liệu từ `entities` và ghép với hình từ `assets` để vẽ ra màn hình.
- `main.py` giữ vòng lặp gọn nhẹ, mỗi frame gọi `game.update()` rồi `game.draw()`.

### Vòng đời trạng thái game (`entities.state`)

```mermaid
stateDiagram-v2
    [*] --> state_menu : Mở game (state = 0)
    state_menu --> state_playing : Nhấn nút "Chơi ngay" (state = 1)
    state_playing --> state_end : Chạm vạch đích hoặc hết tim (state = 2)
    state_end --> [*] : Đóng cửa sổ (X)
```

## Tính năng hiện tại

- Màn hình bắt đầu (`bg1.jpg`) kèm hướng dẫn phím/vật phẩm và nút **Chơi ngay**
- Màn hình chơi 900×686 với nền hồ Tây, phao ngăn làn và 2 làn sóng cuộn riêng theo tốc độ từng thuyền
- Hai thuyền rồng di chuyển dọc bằng bàn phím (`W/S` và `↑/↓`)
- Đá chướng ngại vật (giảm tốc) và năng lượng (tăng tốc, hồi lại sau 6 giây) kèm xử lý va chạm
- Thanh tiến độ phía trên với 2 bóng chạy theo tốc độ từng thuyền và vạch đích lá cờ
- Hệ thống tim (có thể bật/tắt nhanh bằng `heart_on` trong `settings.py`)
- Nhạc nền lặp vô hạn và âm thanh riêng khi đâm đá / ăn năng lượng
- Màn hình kết thúc: dừng toàn bộ chuyển động, hiển thị thông báo thắng/hoà đúng màu thuyền và hiệu ứng pháo hoa rơi

## Định hướng phát triển (dự kiến)

- Nút **Chơi lại** (`play_again.png`) sau khi kết thúc ván
- Âm thanh kết thúc (`end_sound.wav`) khi có người thắng
- Màn hình cài đặt (bật/tắt âm thanh, bật/tắt chế độ tim, đổi ngôn ngữ Việt/Anh — tài nguyên đã có sẵn trong `Data/Setting/`)

## Công nghệ

- Python 3.12
- Pygame
