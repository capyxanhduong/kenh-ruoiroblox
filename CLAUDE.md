# Luật sản xuất kênh Ruồi Roblox — Chuẩn 6 Mảng (ĐÃ TINH CHỈNH 2026-12-24)

Làm việc với chủ kênh bằng **tiếng Việt**, nói chuyện gọn, dễ hiểu, thực dụng — không phức tạp hóa vấn đề. Đây là bộ luật duy nhất và cố định cho mọi tập phim và mọi phiên làm việc trong repo này.

## 0. Tài liệu chuẩn bắt buộc phải đọc trước mọi phiên
1. **Bộ quy chuẩn 6 mảng (đúc kết từ 4 clip mẫu 720p, đã duyệt 100%):**
   - `quy-trinh/phan-tich-mau/mang-1-nhip-cat.md` — Nhịp cắt & cách chia cảnh
   - `quy-trinh/phan-tich-mau/mang-2-goc-may.md` — Góc máy & khung hình dọc 9:16
   - `quy-trinh/phan-tich-mau/mang-3-dien-xuat.md` — Diễn xuất & đổi mặt nhân vật
   - `quy-trinh/phan-tich-mau/mang-4-boi-canh.md` — Bối cảnh, đồ đạc & bề mặt
   - `quy-trinh/phan-tich-mau/mang-5-anh-sang.md` — Ánh sáng & màu sắc (5 bộ không khí)
   - `quy-trinh/phan-tich-mau/mang-6-am-thanh-chu.md` — Âm thanh 3 lớp & chữ chạy tô đỏ
   - `quy-trinh/phan-tich-mau/mau-dao-dien.md` — Mẫu file Đạo diễn chuẩn để Gemini viết & Claude Code thi công 1:1
2. **Thông số nhân vật Ruồi (đã khóa dáng & ngoại hình):** `quy-trinh/ruoi-thong-so.md`. KHÔNG sửa tỷ lệ, kích thước, màu áo, kiểu tóc của Ruồi khi chủ kênh chưa yêu cầu.

## 1. Hệ module sống trong `scripts/` & kho lưu trữ
- `ruoi_gneef.py`: dựng Ruồi (`tao_ruoi`, `dat_tu_the`, `doi_mat`) — khối R6 cứng, **quần áo mịn sạch** (không phủ vải bố sần), hỗ trợ `scale`, `mo_hoi`.
- `toc_ruoi.py`: tóc đầu đinh trơn đen (mẫu 11).
- `bieu_cam_gneef.py`: **14 nét mặt chuẩn** (`1024×1024`) + tùy chọn ký hiệu 2D sát mặt (`mo_hoi`, `lap_lanh`, `ngai_tim`, `run`).
- `so_nguc_gneef.py`: chữ/số phát sáng 3 lớp + đèn hắt màu ra xung quanh.
- `pbr_that.py`: vật liệu vân thật cho **BỐI CẢNH** (gỗ, tường gạch, đá lát, cỏ, thảm) từ `assets/pbr_polyhaven/bo.json`.
- `boi_canh.py`: tiện ích dựng phòng, gỗ, vữa, chữ 3D làm biển hiệu tiếng Việt.
- `chat_kenh.py`: **5 bộ không khí ánh sáng & màu sắc** (`ngoai_troi_nang`, `trong_nha_sang`, `trong_nha_lanh`, `den_vang_am`, `dem_lanh_bao`, `toi_kinh_di`) + đèn dịu riêng soi mặt nhân vật chính + đèn viền cho nhân vật bí ẩn.
- `dao_cu_hoi1.py`: tiện ích dựng nhân vật phụ R6 (`nguoi`), đạo cụ, số phát sáng.
- `ghep_final.py`: hậu kỳ 1 lệnh chuẩn **`1080×1920`, `30fps`, `-14 LUFS`**, phụ đề **chữ thường 2–4 từ/dòng có tô ĐỎ từ khóa**, hỗ trợ **nhiều đoạn nhạc nền + tiếng động (SFX)**.
- `bang_tu_the.py`, `anh_nhan_vat.py`, `buoc1_duyet_ruoi.py`, `buoc2_duyet.py`: các script kiểm tra nhanh dáng/góc.

**`_archive/` chỉ là kho lưu trữ:** CẤM đọc, import hoặc copy logic từ `_archive/`. Chủ kênh chỉ định mới mở.

## 2. Công cụ duy nhất
- **100% headless Blender 5.3** (`blender -b --factory-startup --python ...`) cho dựng hình, hoạt ảnh, ánh sáng và render.
- **CẤM TUYỆT ĐỐI:** Không dùng engine bên ngoài, không quay màn hình thủ công.

## 3. Trụ cột 6 mảng (KHÔNG ĐƯỢC VI PHẠM)

1. **Nhịp cắt & cấu trúc (Mảng 1):**
   - Một tập ~2:35 chia **~95–105 cảnh**, trung bình **1,5–1,7 giây/cảnh** (80–90% nằm trong 1,0–2,5s), nhịp đều từ đầu tới cuối.
   - **1 ý nhỏ (5–9 chữ) = 1 cảnh**, cắt ngay khi giọng đọc sang ý/hành động mới.
   - **100% cắt thẳng** (không fade đen, không mờ chồng). Chỉ cắt dồn **0,4–0,7s** ở pha tua nhanh/giật mình; chỉ giữ dài **3–5s** ở 1–2 cảnh lộ bài đắt giá và cảnh chốt cuối.
   - Ngoại lệ duy nhất: cao trào diễn ra ở **đúng 1 địa điểm + đếm ngược thời gian thực** mới dùng cú máy liền mạch (nhưng cứ 1,5–2,5s vẫn lia/bay sang đối tượng mới).
   - Đi đúng khung **4 chặng:** Luật thị trấn (15–25%) → Chuyện riêng của Ruồi (15–25%) → Biến cố & Cú lật (50–60%) → Kết gọn & câu chốt (8–10%).

2. **Góc máy & khung hình dọc 9:16 (Mảng 2):**
   - Dùng đúng **5 cỡ khung:** Trung cảnh (45–50%), Cận mặt (20–25%), Cận đồ vật (10–15%), Toàn cảnh (10–15%), Từ trên cao nhìn xuống (1–3 lần/tập để giải thích không gian/khoảng cách).
   - **Vùng chữ chạy cố định ở 66–70% từ trên xuống** → mặt/mắt nhân vật luôn đặt ở **25–42% trên**, đồ vật/chữ cần đọc đặt ở **20–60%**, không bao giờ bị phụ đề che.
   - **`use_dof = False`** trên mọi camera, hậu cảnh luôn rõ và kín 100%, không lộ nền trống.
   - **Hơn 95% cảnh máy quay KHÔNG đứng chết một chỗ:** cảnh #1 (`0:00`) luôn bay/lướt vào mạnh; đa số cảnh tiến chậm 5–15% hoặc trượt/xoay nhẹ êm ái; cảnh căng thẳng/giật mình nghiêng máy **5°–12°**.
   - Hai cảnh liền nhau trong cùng 1 bối cảnh **bắt buộc đổi cỡ hoặc đổi chiều nhìn** (Rộng ↔ Sát, Sau lưng/Qua vai ↔ Trước mặt, Người nhìn ↔ Thứ đang nhìn).

3. **Diễn xuất & đổi mặt R6 (Mảng 3):**
   - Khối R6 cứng (không gập khuỷu, không gập gối). **1 cảnh 1,5s = ĐÚNG 1 hành động vật lý rõ ràng**, vào tư thế gọn trong 0,2–0,4s; khi đứng yên luôn có nhích đầu/thở nhẹ.
   - **KHÔNG nhép miệng (không lip-sync từng chữ):** khi có thoại trực tiếp chỉ đổi sang mặt há miệng/hét kết hợp cử động đầu/tay.
   - **Đổi mặt "nhảy tách" ngay giữa cảnh** ở cảnh tâm lý/bất ngờ đúng từ nhấn trong giọng đọc + kèm nhích/quay đầu nhẹ.
   - **Cho phép dùng có chọn lọc** ký hiệu cảm xúc 2D sát mặt (`mo_hoi`, `lap_lanh`, `ngai_tim`, `run`) ở pha cảm xúc mạnh.
   - Nhân vật phụ/đám đông chỉ làm **1 động tác lặp đơn giản**; **người lớn cao to hơn Ruồi 1,25–1,35 lần**.

4. **Bối cảnh, đồ đạc & bề mặt (Mảng 4):**
   - **Tách chất liệu rõ ràng:** **Nhân vật sạch mịn + chi tiết trang phục sắc nét** (KHÔNG phủ vải bố sần lên quần áo nhân vật); **bối cảnh dùng vân bề mặt thật** (tường gạch, gỗ, đá lát đường, thảm, cỏ).
   - **Biển chữ tiếng Việt to rõ trong cảnh** (tên tiệm, nhãn cửa phòng, bảng lớp, bảng điện tử...) để đọc ra bối cảnh trong 0,2 giây; lồng tên kênh tự nhiên vào 1–2 biển nền.
   - Khối gọn vuông vắn, mỗi phòng chỉ cần vỏ kín + đồ phá trống tường + 2–4 món định danh.
   - **Mỗi tập gom gọn trong 3–5 bối cảnh chính**, tái sử dụng nhiều góc quay. Đạo cụ chủ chốt phóng to 15–25%.

5. **Ánh sáng & màu sắc (Mảng 5):**
   - Render engine: **EEVEE**, Color Management: **`AgX`** với Look **`AgX - Punchy`**, **`use_dof = False`**.
   - Đổi ánh sáng rõ rệt theo **5 bộ không khí** (`chat_kenh.py`): Ngoài trời nắng đẹp / Trong nhà sáng (hoặc lạnh) / Đèn vàng ấm / Đêm lạnh & Mưa bão / Cực tối kinh dị.
   - **Cho phép hậu cảnh & kẻ bí ẩn tối sâu (50–75% khung hình)** ở cảnh đêm/buồn/kinh dị để ra đúng không khí; kẻ bí ẩn đánh viền sáng vai/đầu thay vì chiếu thẳng mặt.
   - **Luật bất di bất dịch:** **mặt nhân vật chính luôn đủ sáng (sáng hơn nền ~1,5–2,5 lần)** trong mọi loại cảnh; nguồn phát sáng (đèn, LED, phép) phải có quầng mềm và hắt màu lên mặt/sàn gần đó.

6. **Âm thanh & chữ chạy (Mảng 6):**
   - Xuất chuẩn **`1080×1920` (9:16), `30fps`, `-14 LUFS`** (`scripts/ghep_final.py`).
   - **Phụ đề:** font không chân siêu đậm, **chữ thường đúng chính tả** (KHÔNG viết in hoa hết), ngắt cụm có nghĩa **2–4 chữ trên đúng 1 dòng**, chân chữ **70% từ trên xuống** (tâm 68%), màu trắng viền đen gọn + **tô ĐỎ rực (`#FF1E1E`) từ khóa nhấn**, hiện thẳng lập tức không phóng/nhảy.
   - **Âm thanh 3 lớp:** 1 giọng kể rõ nhanh (~4 chữ/giây, cắt khoảng lặng thừa) + **2–3 mảng nhạc nền đổi theo chặng** (kèm ngắt nhạc 0,5s ở điểm nhấn) + **tiếng động (SFX)** đặt sát từng hành động vật lý.

## 4. Vai trò cố định (Gemini Đạo diễn vs Claude Code Đội thi công 3D)
- **Gemini (Đạo diễn):** viết kịch bản, viết **file Đạo diễn `.md`** theo mẫu `quy-trinh/phan-tich-mau/mau-dao-dien.md` (chi tiết từng giây: danh sách 3–5 bối cảnh + biển chữ, cỡ khung, góc máy, hướng & tốc độ nhích máy, 1 hành động + biểu cảm + điểm đổi mặt, 1 trong 5 bộ ánh sáng, mốc đổi nhạc nền, danh sách SFX, phụ đề tô đỏ) và xuất **`cutlist_<tap>.json`**.
- **Claude Code (Đội thi công 3D):** đọc và dựng **đúng 1:1 theo file Đạo diễn & `cutlist_*.json`** bằng Blender 5.3.
- **CẤM** tự chế thêm góc máy, tự đổi nhịp cắt, tự thêm/bớt thoại hay tự đổi ánh sáng/biểu cảm ngoài file Đạo diễn.

## 5. Phần cứng & 3 Cổng duyệt bắt buộc
- **Phần cứng mục tiêu:** RTX 5060 Ti (8GB VRAM).
- **Song song tối đa:** **2 worker Blender** cùng lúc (`--phan 0/2` và `--phan 1/2`). Không chạy quá 2 worker để tránh tràn VRAM.
- **Luôn chạy đủ 3 cổng duyệt (dừng chờ chủ kênh duyệt xong từng cổng mới qua cổng tiếp theo):**
  1. **Cửa 1 (Khóa cảnh & chất liệu):** render lưới **6–9 ảnh `1080×1920`** đại diện các bối cảnh, ánh sáng, biển chữ và nhân vật chính.
  2. **Cửa 2 (Bản nháp nhịp):** render video nháp **`360×640 @ 4 samples, 30fps`** ghép đủ voice + nhạc + SFX + phụ đề tô đỏ để kiểm tra nhịp cắt, nhích máy và diễn xuất.
  3. **Cửa 3 (Bản Final):** render cuối **`1080×1920 @ 8 samples, 30fps`**, hậu kỳ qua `scripts/ghep_final.py` chuẩn **`-14 LUFS`**.

## 6. Bảo mật Repo Public
- Repo GitHub ở chế độ **Public**.
- **TUYỆT ĐỐI KHÔNG** commit `.blend`, `.mp4`, `.mp3`, `.wav`, ảnh output nặng, cache texture tự sinh (`assets/textures_gneef/`, `assets/faces_gneef/`), hay bất kỳ API key / token / secret nào.
- Mọi file output render và video final lưu ngoài repo tại `C:\Projects\kenh-ruoiroblox-out\`.
