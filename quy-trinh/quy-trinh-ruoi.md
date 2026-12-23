# Quy trình sản xuất chuẩn @Gneef (Headless Blender 5.3)

Tài liệu tóm tắt quy trình chạy thực tế theo luật trong `CLAUDE.md`.

## 1. Chuẩn bị môi trường (1 lần)
- Cài **Blender 5.3** (`blender -b`) và **Python 3.12+** có sẵn `Pillow` (`pip install pillow`) + `ffmpeg`.
- Sinh trước hoặc để tự động sinh bộ texture vải & bề mặt 1024×1024:
  ```powershell
  python scripts/vai_gneef.py
  ```
  Texture được lưu tại cache cục bộ `assets/textures_gneef/` (đã ignore trong `.gitignore`).

## 2. Quy trình cho mỗi tập (3 cổng duyệt bắt buộc)

| Cổng | Mục tiêu | Thông số |
|---|---|---|
| **Cửa 1** | Khóa style, vật liệu vải, mặt 2D, ánh sáng | Lưới 6 ảnh `1080x1920`, EEVEE `AgX - Punchy`, `use_dof = False` |
| **Cửa 2** | Duyệt nhịp cắt, diễn xuất, phụ đề | Nháp `360x640 @ 4 samples`, `24fps`, tối đa 2 worker (`--phan 0/2`, `--phan 1/2`) |
| **Cửa 3** | Xuất bản cuối | Final `1080x1920 @ 8 samples`, `24fps`, hậu kỳ `scripts/ghep_final.py` chuẩn `-15 LUFS` |

## 3. Hậu kỳ 1 lệnh (`scripts/ghep_final.py`)
```powershell
python scripts/ghep_final.py <input.mp4> --voice voice.mp3 --music nhac.mp3 --srt sub.srt --name tap01
```
- Phụ đề tự động tách thành từng cụm **1–2 chữ**, font không chân siêu đậm màu trắng viền đen dày, căn giữa ngang tại **67% từ trên xuống**.
- Video final lưu tại `C:\Projects\kenh-ruoiroblox-out\<name>.mp4`.
