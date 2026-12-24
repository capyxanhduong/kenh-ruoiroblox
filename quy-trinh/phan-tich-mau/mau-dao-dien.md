# Mẫu File Đạo diễn Chuẩn (Gemini viết → Claude Code dựng 3D 1:1)

Mỗi tập mới (hoặc bài test mù 1:1), Đạo diễn đọc 6 file `mang-1..6` + `voice` + `kịch bản` và xuất **đúng 1 bộ hồ sơ** gồm:
1. **`dao-dien_<tap>.md`** (theo đúng cấu trúc 5 phần bên dưới — ngắn gọn, rõ từng thông số, không mơ hồ).
2. **`cutlist_<tap>.json`** (bản JSON máy đọc được khớp 1-1 với bảng phân cảnh).
3. **`sub_<tap>.srt`** (phụ đề giữ chữ thường chuẩn chính tả, bọc `*từ đỏ*` cho từ khóa nhấn).
4. **`audio_<tap>.json`** (mốc đổi 2–3 mảng nhạc nền BGM, mốc ngắt nhạc 0,5s `duck`, và danh sách tiếng động `sfx`).

---

## Cấu trúc bắt buộc của `dao-dien_<tap>.md`

### Phần 1 — Thông tin chung & 4 Chặng câu chuyện
- **Tên tập / thời lượng voice:** `mm:ss` (`30fps`, `-14 LUFS`)
- **Tổng số cảnh dự kiến:** `~95–105 cảnh` (trung bình `1,5–1,7s/cảnh`, 100% cắt thẳng — trừ cao trào 1 không gian đếm ngược)
- **Chia 4 chặng:**
  - Chặng 1 (Luật thị trấn): `0:00 – 0:xx` | Nhạc nền 1 (vui tươi / tinh nghịch)
  - Chặng 2 (Chuyện riêng Ruồi): `0:xx – 0:xx` | Nhạc nền 1
  - Chặng 3 (Biến cố & Cú lật): `0:xx – 2:xx` | Nhạc nền 2 (căng thẳng hoặc piano trầm)
  - Chặng 4 (Kết gọn & câu chốt): `2:xx – hết` | Nhạc nền 3 (vui tươi / ấm áp)

### Phần 2 — Danh sách 3–5 Bối cảnh chính & Biển chữ tiếng Việt
Mỗi bối cảnh ghi gọn 4 dòng để đội 3D dựng 1 lần rồi quay nhiều góc:
- **`BC1 — <Tên bối cảnh>`**
  - **Vỏ không gian & vân bề mặt:** tường/sàn/trời loại gì (dùng vân thật `pbr_that.py` cho gạch, gỗ, đá, cỏ, thảm).
  - **2–4 món đồ định danh & đạo cụ chủ chốt (phóng to 15–25%):** liệt kê ngắn.
  - **Biển chữ tiếng Việt bắt buộc trong cảnh:** ghi đúng nguyên văn chữ trên biển/cửa/bảng (cài tên kênh *RUỒI ROBLOX* vào 1–2 biển nền).
  - **Ánh sáng mặc định:** chọn 1 trong 5 bộ (`ngoai_troi_nang`, `trong_nha_sang`, `trong_nha_lanh`, `den_vang_am`, `dem_lanh_bao`, `toi_kinh_di`).

### Phần 3 — Danh sách Nhân vật trong tập
- **Nhân vật chính:** `Ruồi` (`scripts/ruoi_gneef.py`, `scale=1.0`, quần áo mịn sạch; ghi rõ nếu có cảnh hồi tưởng cần `scale=0.7–0.85`).
- **Nhân vật phụ:** liệt kê tên, vai trò, màu áo/tóc, **`scale` (`1.25–1.35` cho người lớn, `1.0` cho bạn cùng tuổi, `0.7` cho em nhỏ)**, và nếu là nhân vật bí ẩn trong tối thì ghi chú dùng `den_vien_bi_an`.

### Phần 4 — Bảng phân cảnh chi tiết từng giây (1 ý nhỏ = 1 cảnh)
Mỗi cảnh trình bày gọn theo đúng mẫu 7 mục (đủ để Claude Code dựng 1:1 không phải đoán):

```markdown
### S01 | 0:00.0 – 0:02.0 (2,0s) | Bối cảnh: BC1 | Ánh sáng: ngoai_troi_nang
- **Lời thoại & phụ đề đỏ:** Ở thị trấn này, ai cũng có *siêu năng lực*
- **Góc máy & tiêu cự:** Chéo 3/4 góc rộng (`26mm`), hơi thấp hất lên (`0°`). Hậu cảnh: phố thị trấn + tiệm ảnh kín khung.
- **Chuyển động máy (`may_quay.py`):** **Bay vút cực nhanh** xuyên từ ngoài đường lao thẳng qua cửa vào trong (vào nhanh 0,4s đầu, phanh êm).
- **Hành động & tương tác (BẮT BUỘC có chuyển động):** Ruồi bước nhanh đẩy cửa bước vào, 2 người bên trong quay phắt đầu nhìn theo (tuyệt đối không đứng đơ).
- **Mặt & đổi mặt:** `cuoi_nhe` → nhảy sang `o_do` ở giây 1,2s + ngẩng đầu nhìn quanh.
- **Âm thanh:** BGM 1 vào; SFX tiếng *vút* mạnh mở đầu + tiếng mở cửa.
```

> **Kiểm soát chất lượng trước khi bàn giao cho Claude Code (5 câu chặn lỗi chết người):**
> 1. **Mọi cảnh có hành động & chuyển động thật không?** (Có cảnh nào nhân vật đứng đơ nhìn ống kính hoặc dang tay chữ A không? → Sửa ngay thành tay chạm vật / tương tác 2 người!)
> 2. **Camera có GIẬT NHANH / LIA NHANH (`may_quay.py`) không?** (Có cảnh nào ghi "tiến chậm 8%" rùa bò hay đặt chính diện vuông góc tường lặp lại không? → Đổi góc chéo 20°–45° / sau vai / cận tay / thấp hất lên / từ trên xuống + tăng lực lia!)
> 3. **2–3 cảnh liên tiếp có nối thành chuỗi hành động mượt không?** (Cầm vật → ôm vật; lia vào phòng → cận tay thao tác → góc thấp nhân vật bước tới).
> 4. **Mặt nhân vật & vật cần đọc** đã nằm trên vạch 60% Y (né chữ chạy ở 70% Y) chưa?
> 5. **Biển chữ & ánh sáng:** không treo biển "PHÒNG KHÁCH" trong nhà riêng; ban ngày ngoài trời phải có nắng chéo đổ bóng rõ, trời xanh đậm.

### Phần 5 — Kế hoạch Âm thanh (`audio_<tap>.json`) & Phụ đề (`sub_<tap>.srt`)
- Liệt kê bảng mốc đổi nhạc nền, mốc ngắt nhạc 0,5s, và danh sách SFX gắn theo giây.
- Ghi nguyên văn `.srt` với `*từ đỏ*` đúng 3 nhóm từ khóa (luật chính / con số & mốc thời gian / nguy hiểm & tiếng động mạnh).
