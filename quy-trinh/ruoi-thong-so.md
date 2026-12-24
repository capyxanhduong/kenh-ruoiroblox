# Ruồi — thông số chuẩn (chủ kênh duyệt 2026-12-23)

Phiên nào dựng Ruồi cũng **gọi code, không dựng lại bằng tay**: `scripts/ruoi_gneef.py`.
File này thay các số đo Ruồi cũ (kể cả `nhan_vat_gneef.tao_nhan_vat_gneef("ruoi")` và mục kính / tóc bù xù trong spec Bước 1).

## Dựng và đặt tư thế
```python
import sys; sys.path.insert(0, r"C:\Projects\kenh-ruoiroblox\scripts")
import ruoi_gneef as R
import so_nguc_gneef as S

ruoi = R.tao_ruoi(bieu_cam="cuoi_nhe")                  # đứng ở gốc, mặt nhìn -Y, đế giày z = 0
S.tao_so_nguc("dem", arm=ruoi["arm"])                   # (tuỳ cảnh) "dem" = 50,000 | "vo_cuc" = ∞ — gọi TRƯỚC khi dời người
R.dat_tu_the(ruoi, tay_phai=(0, 150, 0), dau=(0, 0, -8), vi_tri=(1.0, 0.5, 0), huong=30)
R.doi_mat(ruoi, "cuoi_tit")
```
Chạy bằng Blender 5.3 (`blender -b --factory-startup --python <file>`). **Quần áo Ruồi dùng chất liệu mịn sạch** (không phủ vải bố sần) để nổi bật khỏi bối cảnh; ảnh PBR thật trong `assets/pbr_polyhaven/` chỉ dùng cho **bối cảnh** (gỗ, gạch, đá, cỏ, thảm).

### `dat_tu_the` (độ; phải/trái là của Ruồi; mỗi lần gọi đặt lại TOÀN BỘ tư thế)
- `tay_phai`, `tay_trai`, `chan_phai`, `chan_trai` = `(truoc, ngang, xoay)`. Tay mặc định `(0, 14, 0)`, chân `(0, 0, 0)`.
- `dau`, `than` = `(cui, quay, nghieng)`: cúi trước, quay sang trái, nghiêng sang trái.
- `vi_tri` = gốc dưới chân; `huong` = xoay cả người, 0 = nhìn -Y.
- Có thể truyền `scale=...` trong `tao_ruoi(..., scale=0.75)` cho cảnh hồi tưởng lúc nhỏ; người lớn đứng cạnh Ruồi dựng `scale=1.25–1.35`.

| Tư thế | Tham số |
|---|---|
| Vẫy tay | `tay_phai=(0,150,0), dau=(0,0,-8)` |
| Chỉ tay | `tay_trai=(92,8,0)` |
| Đi bộ | tay `(±35,6,0)` ngược chân `(∓28,0,0)`, `than=(6,0,0)` |
| Chạy | tay `(-65,8,0)`/`(75,8,0)`, chân `(48,0,0)`/`(-45,0,0)`, `than=(18,0,0)`, `dau=(-10,0,0)` |
| Ngồi | hai chân `(90,0,0)`, tay `(22,5,0)`, `vi_tri` z = (độ cao mặt ngồi) - 0.525; ngồi bệt sàn: z = -0.525 |
| Giơ hai tay | `(150,18,0)` |
| Buồn | `dau=(24,0,0), than=(12,0,0)` |

Giới hạn khối R6: không gập khuỷu, không gập gối. Ngồi trên mặt cao h thì đặt `vi_tri` z = h - 0.525.
Nằm: xem `me_ngu` trong `scripts/boi_canh.py`.

## Số đo (1 stud = 0,35 m) — cao toàn thân 1,84 m, chân : thân : đầu = 38 : 38 : 24
**Luật khoá: tay = thân = chân = 0,70 m** (chân tính cả giày).

| Bộ phận | Kích thước rộng × sâu × cao (m) | Tâm / trục khớp |
|---|---|---|
| Thân | 0,70 × 0,35 × 0,70 | z 0,70–1,40; khớp eo (0, 0, 0,70) |
| Đầu (trụ bo) | đường kính 0,448, cao 0,438 | tâm z 1,601; khớp cổ (0, 0, 1,40) |
| Tay | 0,35 × 0,35 × 0,70 | x ∓0,526; khớp vai (∓0,525, 0, 1,31) |
| Chân | 0,35 × 0,35 × 0,70 | x ∓0,176; khớp hông (∓0,175, 0, 0,70) |
| Giày | cao 0,147 (21% chân), mũi nhô 0,03 | đế z 0 |
| Ảnh mặt | khổ 0,743 m, tâm thấp hơn tâm đầu 0,025 | vỏ cong, không đổ bóng |

## Ngoại hình khoá
- **Tóc:** đầu đinh TRƠN đen `#141417`, không gai, không chỏm (`toc_ruoi` mẫu 11).
- **Không kính.**
- **Da:** `#FFE0B2` (vật liệu dùng albedo `#FFCF8E`, mịn lì sạch).
- **Hoodie:** chất liệu **mịn sạch** (không vân vải bố sần); trên vàng `#FACC15` 42%, dưới đen than `#1F2229` 58%; mũ sau gáy, 2 dây rút trắng đầu bạc, khoá kéo bạc; tay áo phủ hết tay, chỉ lộ da ở đầu tay.
- **Quần:** `#3B4552`. **Giày:** trắng `#F9FAFB`, đế vàng. **Túi đeo chéo đen** vai trái → hông phải.
- **Mặt (14 biểu cảm chuẩn trong `bieu_cam_gneef.py`):**
  `cuoi_nhe`, `cuoi_tit`, `tu_dac`, `nghiem_tuc`, `o_do`, `het_to`, `lo_lang_gon_song`, `tuc_gian_mo_mat`, `can_rang_nham_mat`, `buon_ba`, `hoang_so_trang_mat`, `khoc_nuoc_mat`, `nham_mat_u_u`, `chet_x_x`.
  Hỗ trợ thêm ký hiệu cảm xúc 2D nhẹ sát mặt (`phu_hieu="mo_hoi" | "lap_lanh" | "ngai_tim" | "run"`) khi kịch bản yêu cầu.

## Kiểm
`scripts/bang_tu_the.py` → `kenh-ruoiroblox-out\ruoi_tu_the.jpg` (8 tư thế). `scripts/anh_nhan_vat.py` → 4 góc.
