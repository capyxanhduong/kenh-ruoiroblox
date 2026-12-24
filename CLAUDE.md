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
- `may_quay.py`: đường cong **camera giật nhanh – phanh êm** (`giat_em`, `dat_cam_giat`) giúp mọi cú bay/lia/phóng có lực thay vì trôi chậm rùa bò.
- `dao_cu_hoi1.py`: tiện ích dựng nhân vật phụ R6 (`nguoi`), đạo cụ, số phát sáng.
- `ghep_final.py`: hậu kỳ 1 lệnh chuẩn **`1080×1920`, `30fps`, `-14 LUFS`**, phụ đề **chữ thường to đậm 2–4 từ/dòng có tô ĐỎ từ khóa**, hỗ trợ **nhiều đoạn nhạc nền + tiếng động (SFX)**.
- `bang_tu_the.py`, `anh_nhan_vat.py`, `buoc1_duyet_ruoi.py`, `buoc2_duyet.py`: các script kiểm tra nhanh dáng/góc.

**`_archive/` chỉ là kho lưu trữ:** CẤM đọc, import hoặc copy logic từ `_archive/`. Chủ kênh chỉ định mới mở.

## 2. Công cụ duy nhất
- **100% headless Blender 5.3** (`blender -b --factory-startup --python ...`) cho dựng hình, hoạt ảnh, ánh sáng và render.
- **CẤM TUYỆT ĐỐI:** Không dùng engine bên ngoài, không quay màn hình thủ công.

## 3. Trụ cột 6 mảng (KHÔNG ĐƯỢC VI PHẠM)

1. **Nhịp cắt & tình huống sống (Mảng 1):**
   - Một tập ~2:35 chia **~95–105 cảnh**, trung bình **1,5–1,7 giây/cảnh** (80–90% nằm trong 1,0–2,5s), 100% cắt thẳng (không fade đen, không mờ chồng).
   - **CẤM minh họa kiểu ảnh thẻ vô hồn:** Mỗi cảnh phải là **1 hành động / tình huống sống đang diễn ra**, ưu tiên nối chuỗi 2–3 cảnh liên hoàn cho cùng 1 hành động (cầm ảnh sau vai → ôm ảnh vào ngực; lia vào xưởng → cận tay vẽ → góc thấp cháu đi tới). Khi lời nói *"nhiều nhà / chỗ khác"* thì phải đổi sang bối cảnh khác.
   - Chỉ cắt dồn **0,4–0,7s** ở pha tua nhanh/giật mình; chỉ giữ dài **3–5s** ở 1–2 cảnh lộ bài đắt giá và cảnh chốt cuối.
   - Đi đúng khung **4 chặng:** Luật thị trấn (15–25%) → Chuyện riêng của Ruồi (15–25%) → Biến cố & Cú lật (50–60%) → Kết gọn & câu chốt (8–10%).

2. **Góc máy đa dạng & camera GIẬT NHANH (Mảng 2):**
   - **KHÔNG BAO GIỜ trượt rùa bò đều 5–10%:** Mọi cú bay/lia/phóng dùng đường cong **giật nhanh – phanh êm (`may_quay.py`: đi ~80% quãng đường trong 0,3–0,4s đầu rồi hãm êm)**. 2 giây đầu (`0:00`) bắt buộc bay vút cực nhanh để hút mắt ngay lập tức.
   - **85% cảnh đặt góc chéo (20°–45°) & đổi góc gắt liên tục:** xoay vòng **Chéo 3/4, Sau vai thấy tay cầm vật, Cận sát tay hành động, Thấp xéo từ dưới hất lên, Từ trên nhìn xuống tay/đồ vật, Cận mặt** — **CẤM đặt chính diện vuông góc tường lặp lại**. Đổi tiêu cự rõ: ống rộng (`24–30mm`) khi bay/lia nhanh, ống sát (`45–65mm`) khi cận tay/mặt.
   - **Vùng chữ chạy ở 65–70% Y** → mặt/mắt nhân vật ở **25–42% Y**, đồ vật/chữ ở **20–60% Y**. **`use_dof = False`**, hậu cảnh kín 100%.

3. **LUÔN CÓ HÀNH ĐỘNG & CHUYỂN ĐỘNG (Mảng 3):**
   - **LUẬT SỐ 1: Trong video lúc nào cũng PHẢI có hành động & chuyển động thật** — **CẤM TUYỆT ĐỐI** cảnh nhân vật đứng/ngồi đơ nhìn ống kính. Tay phải luôn chạm/tác động lên đồ vật (cầm ảnh, ôm vào ngực, lật trang, vẽ chữ, ăn cơm, đẩy cửa) hoặc tương tác trực tiếp 2 người.
   - **Tay thả tự nhiên (`8°–14°`), CẤM dang tay chữ A cứng đơ (`30–40°`).** Khối R6 cứng, vào động tác gọn trong 0,2–0,4s.
   - **KHÔNG nhép miệng:** khi có thoại trực tiếp chỉ đổi sang mặt há miệng (`het_to`) kèm cử động đầu/tay. Đổi mặt "nhảy tách" giữa cảnh đúng từ nhấn + nhích đầu.
   - **Cho phép dùng có chọn lọc** ký hiệu 2D sát mặt (`mo_hoi`, `lap_lanh`, `ngai_tim`, `run`). Người lớn cao hơn Ruồi `1,25–1,35` lần.

4. **Bối cảnh, đồ đạc & bề mặt (Mảng 4):**
   - **Nhân vật sạch mịn + chi tiết rõ nét** (KHÔNG phủ vải bố sần lên áo quần); **bối cảnh dùng vân thật** (gạch, gỗ, đá lát, thảm, cỏ) + thảm/đèn bàn/dầm trần tạo độ dày thật.
   - **Biển chữ tiếng Việt tự nhiên:** treo biển ở ngoài phố/cửa hàng/cơ quan (*TIỆM ẢNH*, *CÔNG AN*, *XƯỞNG VẼ*); trong nhà riêng chỉ dán nhãn nhỏ lên cửa khi cần phân biệt nhiều cửa giống nhau (KHÔNG treo biển "PHÒNG KHÁCH" lên tường nhà riêng).
   - Gom gọn **3–5 bối cảnh chính/tập**, đạo cụ chủ chốt phóng to 15–25%.

5. **Ánh sáng & màu sắc (Mảng 5):**
   - **EEVEE + `AgX - Punchy`**, **`use_dof = False`**, dùng 5 bộ không khí trong `chat_kenh.py`.
   - **Ban ngày ngoài trời:** nắng chiếu chéo tạo **bóng đổ rõ trên đất**, trời xanh đậm có mây rõ, màu tươi đậm — **CẤM** để World quá sáng làm hình bị bạc mờ như phủ sương.
   - **Ban đêm / kinh dị:** cho phép nền & kẻ bí ẩn tối sâu 50–75% (`den_vien_bi_an`), luôn giữ **mặt nhân vật chính sáng rõ** (`den_mat_chinh`).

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
