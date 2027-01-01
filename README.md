# Đua Thuyền Rồng 🐉

Game đua thuyền rồng 2D được xây dựng bằng **Python** và **Pygame**, lấy cảm hứng từ trò chơi đua thuyền kinh điển trên Windows.

## Tổng quan

Hai người chơi điều khiển thuyền rồng của mình trên mặt hồ, né tránh các phao nổi di chuyển ngược chiều. Thuyền nào vượt qua đối thủ và sống sót lâu nhất sẽ thắng.

## Cách chơi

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
├── main.py          # Khởi động game, vòng lặp chính, giới hạn FPS
├── game.py          # Vẽ nền, phao, sóng, đá, năng lượng, thuyền
├── entities.py      # Trạng thái thuyền/đá/năng lượng, di chuyển, va chạm
├── assets.py        # Tạo cửa sổ & load hình ảnh
├── settings.py      # Các hằng số cấu hình (kích thước, tốc độ, giới hạn...)
└── Data/            # Tài nguyên (hình ảnh, âm thanh, nhạc nền, cài đặt ngôn ngữ)
```

## Tính năng hiện tại

- Màn hình game 900x686 với icon thuyền rồng
- Nền hồ Tây cuộn vô tận (scrolling background)
- Hai thuyền rồng di chuyển dọc theo trục dọc, điều khiển bằng bàn phím
- Các phao nổi (buoy) di chuyển ngang màn hình tạo chướng ngại

## Định hướng phát triển (dự kiến)

- Va chạm thuyền với phao → kết thúc lượt chơi
- Hệ thống điểm / thành tích, màn hình menu và chơi lại
- Âm thanh va chạm, nhạc nền (tài nguyên đã có sẵn trong `Data/`)
- Hỗ trợ song ngữ Việt / Anh (đã có sẵn file ảnh cho 2 ngôn ngữ)

## Công nghệ

- Python 3.12
- Pygame
