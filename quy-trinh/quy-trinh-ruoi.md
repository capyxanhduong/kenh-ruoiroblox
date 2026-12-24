# Quy trình sản xuất chuẩn 6 Mảng (Headless Blender 5.3)

Tài liệu tóm tắt quy trình chạy thực tế theo luật trong `CLAUDE.md` và 6 file phân tích tại `quy-trinh/phan-tich-mau/`.

## 1. Chuẩn bị môi trường (1 lần)
- Cài **Blender 5.3** (`blender -b`) và **Python 3.12+** có sẵn `Pillow` (`pip install pillow`) + `ffmpeg`.
- **Chất liệu tách 2 lớp:**
  - **Nhân vật (Ruồi & vai phụ):** mịn sạch + vẽ chi tiết 2D sắc nét (không cần vải bố PBR trên áo quần).
  - **Bối cảnh (tường gạch, gỗ, đá lát, cỏ, thảm):** dùng ảnh PBR thật qua `scripts/pbr_that.py`, bộ ảnh khai báo trong `assets/pbr_polyhaven/bo.json` (ảnh `.jpg` không commit vào repo).

## 2. Quy trình cho mỗi tập (File Đạo diễn → 3 Cổng duyệt)
0. **Đạo diễn (Gemini):** xuất file `.md` phân cảnh chi tiết theo `quy-trinh/phan-tich-mau/mau-dao-dien.md` + `cutlist_<tap>.json` + phụ đề `.srt` (có đánh dấu `*từ đỏ*`) + `audio_<tap>.json` (nhạc nền theo chặng & SFX).

| Cổng | Mục tiêu | Thông số |
|---|---|---|
| **Cửa 1** | Khóa 3–5 bối cảnh, biển chữ Việt, ánh sáng (5 bộ), mặt 2D | Lưới **6–9 ảnh `1080×1920`**, EEVEE `AgX - Punchy`, `use_dof = False` |
| **Cửa 2** | Duyệt nhịp cắt 1,5s, nhích máy, diễn xuất & đổi mặt, nhạc/SFX, phụ đề đỏ | Nháp **`360×640 @ 4 samples`, `30fps`**, tối đa 2 worker (`--phan 0/2`, `--phan 1/2`) |
| **Cửa 3** | Xuất bản cuối | Final **`1080×1920 @ 8 samples`, `30fps`**, hậu kỳ `scripts/ghep_final.py` chuẩn **`-14 LUFS`** |

## 3. Hậu kỳ 1 lệnh (`scripts/ghep_final.py`)
```powershell
# Cách 1: 1 file nhạc nền đơn giản
python scripts/ghep_final.py render.mp4 --voice voice.mp3 --music nhac.mp3 --srt sub.srt --name tap01

# Cách 2: Chuẩn 3 lớp (đổi 2-3 mảng nhạc nền theo chặng + chèn SFX + ngắt nhạc 0.5s)
python scripts/ghep_final.py render.mp4 --voice voice.mp3 --audio-plan audio_tap01.json --srt sub.srt --name tap01
```
- Phụ đề tự động ngắt cụm **2–4 chữ có nghĩa trên đúng 1 dòng**, giữ **chữ thường đúng chính tả**, font không chân siêu đậm trắng viền đen, **tô ĐỎ rực** các từ bọc trong `*...*` (hoặc truyền thêm `--tu-do "từ 1,từ 2"`), chân chữ ở **70% từ trên xuống**.
- Xuất `30fps`, chuẩn hóa âm lượng **`-14 LUFS`** (`TP -1.3 dBTP`).
- Video final lưu tại `C:\Projects\kenh-ruoiroblox-out\<name>.mp4`.
