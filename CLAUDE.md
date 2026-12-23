# Luật sản xuất kênh Ruồi Roblox — Chuẩn DNA @Gneef (BẮT BUỘC)

Làm việc với chủ kênh bằng **tiếng Việt**. Đây là bộ luật duy nhất và cố định cho mọi tập phim và mọi phiên làm việc trong repo này.

## Ngay đầu: module sống và kho lưu trữ (khóa 2026-12-23)
**Hệ module sống duy nhất trong `scripts/`:**
- `ruoi_gneef.py`: dựng Ruồi (`tao_ruoi`, `dat_tu_the`, `doi_mat`).
- `so_nguc_gneef.py`: số phát sáng trước ngực Ruồi + đèn hắt + Glare.
- `toc_ruoi.py`: tóc đầu đinh trơn đen.
- `bieu_cam_gneef.py`: 10 mặt Ruồi (Hold Your Breath).
- `pbr_that.py`: vật liệu PBR thật từ `assets/pbr_polyhaven/bo.json`.
- `boi_canh.py`: hai bối cảnh Bước 2 (phòng ngày, phòng đêm).
- `buoc1_duyet_ruoi.py`: lưới duyệt Bước 1.
- `buoc2_duyet.py`: lưới duyệt Bước 2 (4 ô, 2×2).
- `bang_tu_the.py`: bảng kiểm tư thế Ruồi.
- `anh_nhan_vat.py`: 4 góc nhìn nhân vật.
- `ghep_final.py`: hậu kỳ video 9:16, phụ đề, âm thanh `-15 LUFS`.
- `chat_kenh.py`: LookDev chung của kênh (compositor, vân sần bề mặt).
- `dao_cu_hoi1.py`: số ngực, nhân vật phụ, em bé, đạo cụ Tập 1 Hồi 1.
- `duyet_hoi1.py`: lưới duyệt cảnh Hồi 1 (S01–S12, ảnh tĩnh).

**Đọc `quy-trinh/ruoi-thong-so.md` trước mọi phiên.** KHÔNG sửa thông số Ruồi (tỷ lệ, kích thước, màu, tóc, số mặt) khi chủ kênh chưa yêu cầu.

**`_archive/` chỉ là kho lưu trữ:** CẤM đọc, import hoặc copy logic từ `_archive/`. Chủ kênh chỉ định mới mở.

## 0. Nhân vật Ruồi (chốt 2026-12-23, THAY mọi mô tả Ruồi bên dưới)
Đọc `quy-trinh/ruoi-thong-so.md`. Dựng bằng `scripts/ruoi_gneef.py` (`tao_ruoi`, `dat_tu_the`, `doi_mat`). Không dựng Ruồi bằng code cũ đã lưu trong `_archive/`.

## 1. Benchmark & Công cụ duy nhất
- **Benchmark duy nhất:** **@Gneef**.
- **Kho 3 video mẫu chuẩn @Gneef:** https://drive.google.com/drive/folders/1lpwi5pY45Fczxmrkb0Q1WnrV_ReUcva0
- **Công cụ dựng hình & render:** 100% **headless Blender 5.3** (`blender -b --python ...`).
- **CẤM TUYỆT ĐỐI:** Không dùng engine bên ngoài, không dùng plugin đồng bộ cũ, không dùng quay màn hình thủ công. Mọi cảnh, nhân vật, vật liệu, ánh sáng, hoạt ảnh và render đều chạy bằng Python trong Blender 5.3 headless.

## 2. Trụ cột đồ họa & đạo diễn @Gneef (KHÔNG ĐƯỢC VI PHẠM)

1. **Vật liệu thật:** trang phục và bề mặt bối cảnh dùng ảnh PBR thật qua `pbr_that.py`.
   - **CẤM** vật liệu nhựa 1 màu phẳng trên trang phục và bề mặt bối cảnh.

2. **Ánh sáng sáng trong, mặt nhân vật luôn rõ:**
   - Render engine: **EEVEE**, Color Management: **`AgX`** với Look **`AgX - Punchy`**, **`use_dof = False`** trên mọi camera.
   - Luôn có **front fill mềm chiếu thẳng mặt** để mặt nhân vật **KHÔNG BAO GIỜ bị tối/bẩn**, kể cả trong cảnh đêm.
   - TUYỆT ĐỐI KHÔNG sương mù xám đục hay bóng tối đen bết.

3. **Nhân vật Ruồi:** theo `quy-trinh/ruoi-thong-so.md`. Tỷ lệ, kích thước và tư thế lấy từ file đó, không ghi lại ở đây.

4. **Biểu cảm 10 mặt Ruồi** (`bieu_cam_gneef.py`, danh sách trong `ruoi-thong-so.md`).
   - **Luật diễn xuất cơ thể:** động tác gọn, dứt khoát, **đúng 1 hành động vật lý cụ thể cho mỗi câu thoại**.
   - **CẤM TUYỆT ĐỐI** quờ quạng lố bịch và hiệu ứng comic 2D bay lơ lửng (giọt mồ hôi xanh, đám mây, dấu chấm hỏi, gân đỏ).

5. **Khung hình 9:16 chặt & không lộ nền:**
   - Khung dọc 9:16: đầu + ngực chiếm **70–85% chiều cao khung** ở cảnh thoại/cảm xúc.
   - Góc máy KHÔNG BAO GIỜ được lộ nền trống. Bối cảnh phải kín hậu cảnh.
   - Tỷ lệ đạo cụ quan trọng phóng to 15–25% để đọc rõ trong 0.5 giây trên màn hình điện thoại.

## 3. Vai trò cố định (Gemini vs Claude Code)
- **Gemini** là đạo diễn: viết kịch bản và xuất file **`cutlist_<tap>.json`** (chốt góc máy, thời lượng, thoại, hành động, biểu cảm, ánh sáng).
- **Claude Code** là đội thi công: đọc và thực thi **đúng 1-1 theo `cutlist_*.json`**.
- **CẤM** tự chế thêm góc máy, tự thay đổi nhịp cắt, tự thêm/bớt thoại hay tự đổi cảm xúc ngoài JSON.

## 4. Phần cứng, Thông số xuất & 3 Cổng duyệt bắt buộc
- **Phần cứng mục tiêu:** RTX 5060 Ti (8GB VRAM).
- **Song song tối đa:** **2 worker Blender** cùng lúc (`--phan 0/2` và `--phan 1/2`). Không chạy quá 2 worker để tránh tràn VRAM.
- **Thông số video chuẩn:** dọc `1080x1920` (9:16), **`24fps`**, âm thanh chuẩn hóa **`-15 LUFS`** (`scripts/ghep_final.py`).
- **Phụ đề chuẩn @Gneef:** mỗi lần chỉ hiện **1–2 chữ**, font không chân siêu đậm màu trắng viền đen dày, căn giữa ngang ở vị trí **65–70% từ trên xuống**.
- **Luôn chạy đủ 3 cổng duyệt (dừng chờ chủ kênh duyệt xong từng cổng mới qua cổng tiếp theo):**
  1. **Cửa 1 (Khóa style):** render lưới **6 ảnh `1080x1920`** đại diện các góc máy/ánh sáng/nhân vật chính để khóa chất liệu, mặt và ánh sáng.
  2. **Cửa 2 (Bản nháp nhịp):** render video nháp **`360x640 @ 4 samples`** ghép đủ voice + phụ đề để kiểm tra nhịp cắt và diễn xuất.
  3. **Cửa 3 (Bản Final):** render cuối **`1080x1920 @ 8 samples`**, hậu kỳ ghép âm thanh `-15 LUFS` và phụ đề chuẩn @Gneef.

## 5. Bảo mật Repo Public
- Repo GitHub ở chế độ **Public**.
- **TUYỆT ĐỐI KHÔNG** commit `.blend`, `.mp4`, `.mp3`, `.wav`, ảnh output nặng, cache texture tự sinh (`assets/textures_gneef/`, `assets/faces_gneef/`), hay bất kỳ API key / token / secret nào.
- Mọi file output render và video final lưu ngoài repo tại `C:\Projects\kenh-ruoiroblox-out\`.
