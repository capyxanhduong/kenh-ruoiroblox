# Mảng 2 — Quy chuẩn Góc máy & Chuyển động Camera "Khét" (9:16)

*Đúc kết & tinh chỉnh sau bài đối chiếu 1:1. Cốt lõi cực đơn giản: **góc máy gọn nhưng đa dạng + camera giật/lia NHANH có lực (vào vút rồi hãm êm), tuyệt đối không trôi rùa bò và không đứng chính diện lặp đi lặp lại.***

---

## 1. Luật số 1 — **Camera phải GIẬT NHANH / LIA NHANH có lực** (CẤM trôi rùa bò 5–10% đều đều!)
Điểm tạo ra độ "khét" và giữ chân người xem của kênh mẫu nằm ở **tốc độ vào máy**:
- **Đường cong tốc độ chuẩn (dùng sẵn trong `scripts/may_quay.py`):** đi **~80% quãng đường trong 0,3 – 0,4 giây đầu** rồi **hãm phanh êm** ở phần còn lại của cảnh. Mắt người xem lập tức bị giật vào khung hình ngay khi vừa cắt cảnh!
- **2 giây đầu (`0:00`, cảnh #1 — Hook):** bắt buộc là cú **bay vút cực nhanh** (xuyên từ ngoài vào trong hoặc lao mạnh vào trung tâm) để kéo người xem dính mắt ngay lập tức.
- **Cú lia nối 2 nhịp trong cùng 1 cảnh** (khi muốn nhấn mạnh đồ vật/nhân vật): **lia nhanh sang đối tượng → phóng sát vào đối tượng → giữ 1 nhịp rồi cắt** (không giữ yên 1 khung hình suốt 2 giây).

---

## 2. Luật số 2 — **Đổi góc máy thật đa dạng (CẤM đặt chính diện vuông góc tường lặp lại!)**
Góc máy không cần cầu kỳ, nhưng **85% cảnh phải đặt chéo góc (20°–45°)** để khung hình có chiều sâu 3D rõ rệt — chỉ trừ cảnh cận sát đọc bảng chữ hoặc khung ảnh mới đặt thẳng.

Xoay vòng liên tục **6 góc đơn giản mà cực hiệu quả**:
1. **Góc chéo 3/4 (trung cảnh / toàn thân):** thấy rõ nhân vật đang hành động + đồ vật/người đối diện + góc tường hút sâu.
2. **Góc sau vai (qua vai nhân vật):** thấy rõ bàn tay nhân vật đang cầm/nhìn đồ vật hoặc đang đối diện người khác.
3. **Góc cận sát tay / đồ vật đang hành động:** phóng thẳng vào tay đang lật trang, vẽ chữ, nắm cửa, cầm ảnh, bảng số...
4. **Góc thấp xéo từ dưới hất lên:** làm khung hình có chiều sâu và cảm xúc mạnh (đứa bé nhỏ bé trước bức tường cao, người lớn cao to, phản diện uy hiếp).
5. **Góc từ trên cao nhìn thẳng xuống:** dùng khi cần thấy bàn tay thao tác trên bàn (lật sổ ảnh, trải ảnh) hoặc giải thích khoảng cách/không gian.
6. **Góc cận mặt (ngực lên đầu):** bắt đúng khoảnh khắc biểu cảm mạnh hoặc đổi mặt giữa cảnh.

**Đổi tiêu cự rõ ràng (không dùng mãi 1 tiêu cự):**
- **Ống rộng (`24–30mm`):** dùng cho cú bay vút mở đầu, lia nhanh trong phòng, góc thấp hất lên để không gian hút sâu và lực lia đã mắt.
- **Ống trung/sát (`45–65mm`):** dùng cho cận tay hành động, cận mặt cảm xúc, cận khung ảnh/bảng chữ.

---

## 3. Luật nối 2 góc liền nhau & độ nghiêng máy
- **Cấm** 2 cảnh liền nhau đứng cùng góc hoặc cùng cỡ người. Luôn đổi gắt: **Rộng/Lia vào → Cận sát tay hành động → Thấp xéo/Cận mặt** hoặc **Sau vai → Đảo ra trước mặt**.
- **Nghiêng khung máy nhẹ `5°–12°`** ở các pha giật mình, nổ, hoảng loạn, nguy hiểm.

---

## 4. Đóng khung dọc 9:16 (né vùng chữ chạy)
- Chữ phụ đề nằm ở **65–70% từ trên xuống** → luôn đặt **mặt/mắt nhân vật ở 25–42% trên**, đồ vật/chữ cần đọc ở **20–60%**, không bao giờ bị chữ che.
- **`use_dof = False`**, hậu cảnh luôn rõ nét và kín 100%, không lộ nền trống.

---

## Checklist ghi camera cho từng cảnh trong file Đạo diễn
Mỗi cảnh ghi đúng **4 ý gọn rõ**:
1. **Góc máy & tiêu cự:** (Chéo 3/4 / Sau vai / Cận tay / Thấp xéo hất lên / Từ trên xuống / Cận mặt + rộng `26mm` hay sát `55mm`).
2. **Kiểu giật/lia máy (`may_quay.py`):** (Bay vút nhanh / Lia giật + phanh êm / Lia rồi phóng sát / Bám theo chuyển động — ghi rõ hướng & độ mạnh, không ghi "nhích 8%").
3. **Độ nghiêng:** `0°` (hoặc `5–12°` nếu căng thẳng).
4. **Hậu cảnh kín khung & vị trí mặt/vật:** (nằm vùng 25–55% Y, né chữ ở 70% Y).
