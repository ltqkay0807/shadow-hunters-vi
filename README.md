# Shadow Hunters — Bản Việt Hóa (Thợ Săn Bóng Tối)

Phiên bản **tiếng Việt** kèm **sửa lỗi logic & tương thích Python 3.12** dựa trên dự án mã nguồn mở [amritrau/shadow-hunters](https://github.com/amritrau/shadow-hunters) (giấy phép MIT — bản quyền gốc thuộc về Amrit Rau, Vishal Patel, Max Levatich, Gia Reyes, Joanna Wu).

> **Trò chơi gốc:** *Shadow Hunters* được thiết kế bởi **Yasutaka Ikeda** (Z-Man Games / Group SNE). Xem thông tin trên [Wikipedia](https://en.wikipedia.org/wiki/Shadow_Hunters).

---

## Những gì đã cập nhật so với bản gốc

### 1. Việt hóa toàn bộ
- Toàn bộ giao diện web (`join.html`, `room.html`, `rules.html`), CSS và thông báo/hộp thoại JS (`setup.js`, `gameBoard.js`).
- Toàn bộ tên hiển thị và mô tả cho **3 phe** (`Bóng Tối`, `Thợ Săn`, `Trung Lập`), **6 khu vực**, **11 nhân vật**, và **48 lá bài** (16 Trắng, 16 Đen, 16 Ẩn Sĩ) thông qua từ điển tập trung [shadow-hunters/vi.py](shadow-hunters/vi.py).
- Trang luật chơi tiếng Việt đầy đủ tại `/rules` với ảnh chân dung nội bộ.

### 2. Sửa lỗi logic sát với luật gốc
- **`Diabolic Ritual`:** Cho phép phe Bóng Tối *đã lộ diện* vẫn được hồi đầy máu giống `Advent` và `Chocolate`.
- **`Bloodthirsty Spider` + `Talisman`:** `Talisman` bảo vệ cả chính người rút lá bài (trước đây chỉ chặn sát thương cho mục tiêu).
- **`Mystic Compass`:** Cho phép đổ 2 lần ngay cả khi lần đầu ra `7`, và cho chọn tự do giữa 2 kết quả đổ.
- **`Bob` (7–8 người):** Chỉ lấy toàn bộ trang bị khi hạ gục bằng đòn tấn công trực tiếp.
- **`Ellen`:** Sửa lỗi gán nhầm `target_Player.special` thành `target_Player.character.special`, sửa tên tham số `turn_pos`, và hiển thị đúng tên Ellen cho nạn nhân.
- **`app.py`:** Sửa `return` bị thiếu ở `room_bin_answered()` và kiểm tra `room_id` ở `on_disconnect()`.

### 3. Tương thích Python 3.12 / Flask-SocketIO 5
- Dùng đường dẫn tuyệt đối theo `__file__` cho `templates/` và `static/` (chạy được từ mọi thư mục).
- Thêm `allow_unsafe_werkzeug=True` vào `socketio.run(...)`.
- Thêm `static/deps/socketio-4.8.1.min.js` tương thích với `python-socketio 5.x` / Engine.IO v4.

---

## Cách chạy trên máy

Yêu cầu **Python 3.10+** với các gói:

```bash
pip install flask flask-socketio
```

Chạy server (trên Windows dùng `py` nếu `python` trỏ về Microsoft Store):

```bash
python shadow-hunters/app.py
```

Sau đó mở trình duyệt tại `http://127.0.0.1:5000`. Người chơi cùng mạng Wi-Fi/LAN có thể vào bằng địa chỉ IP máy chủ ở cổng `5000`.

---

## Giấy phép & Ghi công

Phát hành theo **MIT License** — xem tệp [LICENSE](LICENSE).  
Dự án gốc: [https://github.com/amritrau/shadow-hunters](https://github.com/amritrau/shadow-hunters)  
Nhóm tác giả bản web gốc: **Amrit Rau, Gia Reyes, Vishal Patel, Max Levatich, Joanna Wu**.
