# Mảng 5 — Quy chuẩn Ánh sáng & Màu sắc

*Đúc kết từ bộ 4 clip mẫu (720×1280, 30fps). Đã được chủ kênh duyệt 100%. Dùng làm chuẩn để đạo diễn chỉ định không khí ánh sáng, tông màu và độ sáng mặt nhân vật cho đội 3D thi công 1:1.*

---

## 1. Bộ 5 không khí ánh sáng cố định (đổi ánh sáng theo tâm trạng câu chuyện)
Không dùng 1 kiểu ánh sáng đều tăm tắp cho cả tập — đổi hẳn không khí sáng/tối và màu sắc ngay khi câu chuyện chuyển mạch:

| Không khí | Khi nào dùng | Ánh sáng & Tông màu đặc trưng |
|---|---|---|
| **1. Ngoài trời ban ngày nắng đẹp** | Mở đầu giới thiệu thị trấn, đời thường vui vẻ, cái kết sáng sủa | Nắng sáng trong, đều khung (vùng tối rất ít ~2–10%). Trời xanh đậm, mây trắng rõ, màu sắc tươi rực vừa mắt. Có **bóng đổ mềm nhưng rõ hướng** trên mặt đất. |
| **2. Trong nhà ban ngày / đèn trắng** | Lớp học, phòng khách ban ngày, đồn công an, bệnh viện | Sáng trắng gọn gàng, bóng đổ mềm nhẹ. Phòng ở/lớp học ngả **trắng ấm nhẹ**; đồn công an & bệnh viện ngả **trắng xanh lạnh** (nghiêm túc, lạnh lẽo). |
| **3. Trong nhà đèn vàng ấm** | Nhà gỗ buổi tối, phòng học đêm, hành lang đèn tường | Tông **vàng cam ấm sâu** từ đèn trần/đèn bàn/đèn lồng, góc tường tối rõ rệt (~30–45% khung hình). Dùng cho cả cảnh **ấm cúng** lẫn **hồi hộp ban đêm**. |
| **4. Đêm lạnh / Mưa bão / Buồn sâu** | Đêm ngoài trời, phòng ngủ tắt đèn, trời bão ban ngày, cảnh buồn cô đơn | • **Đêm ngoài trời / phòng ngủ tắt đèn:** tông **xanh dương – xanh tím lạnh**, nền tối sâu (~50% khung tối).<br>• **Trời bão ban ngày:** tắt nắng, cả khung hạ về **xám lạnh u ám** kèm mưa.<br>• **Cảnh buồn đêm:** cả phòng tối, chỉ **1 nguồn đèn nhỏ rọi vào nhân vật & đạo cụ chính**. |
| **5. Cực tối căng thẳng / Kinh dị nhẹ** | Trốn trong tủ, nhà kho tối, kẻ bí ẩn ẩn nấp trong góc tối | Hậu cảnh tối sâu tới **60–75% khung hình** (ví dụ tông đỏ sẫm trong tủ gỗ hoặc kho tối om). Nhân vật chính vẫn có ánh dịu lên mặt; còn **kẻ bí ẩn / phản diện cố tình không đánh sáng mặt**, chỉ đánh **viền sáng mảnh quanh vai và đầu** tạo bóng đen rờn rợn. |

---

## 2. Luật bất di bất dịch: **Mặt nhân vật chính luôn sáng hơn nền**
- Kể cả trong những cảnh tối nhất (2 giờ sáng, hành lang tối, trốn trong tủ áo), **vùng mặt nhân vật chính luôn được chiếu sáng dịu đủ rõ** (độ sáng mặt cao gấp ~1,5 – 2,5 lần nền xung quanh).
- Mục tiêu duy nhất: người xem mở điện thoại giảm sáng vẫn đọc rõ **100% mắt, mày và miệng** nhân vật chính trong 0,2 giây.

---

## 3. Phối màu tương phản nóng – lạnh & ánh sáng hắt từ nguồn phát sáng
- **Tương phản nóng – lạnh để hình "bật mắt":**
  - Trời bão xám lạnh ↔ áo mưa vàng chói + bảng số LED xanh lá/đỏ rực.
  - Hành lang đèn vàng cam ấm ↔ phòng ngủ xanh tím tối om sau cánh cửa.
  - Đêm xanh tím lạnh ↔ đèn báo xanh dương sáng hoặc đèn bàn vàng ấm.
- **Nguồn sáng trong cảnh (phép thuật, đèn, bảng LED, bóng đèn nổ):**
  - Luôn có **quầng tỏa sáng mềm xung quanh**.
  - Phải **hắt màu ánh sáng thật lên mặt nhân vật và sàn/tường gần đó** (lửa hắt cam, băng hắt xanh, sét hắt tím, bảng LED hắt đỏ/xanh) để hiệu ứng ăn liền vào bối cảnh 3D.

---

## 4. Điểm phát hiện ngược với repo cũ (cần tinh chỉnh lại)
> ⚠️ **`CLAUDE.md` (mục 2.2)** đang khóa quá cứng ở yêu cầu *"ánh sáng sáng trong... TUYỆT ĐỐI KHÔNG bóng tối đen bết"* mà không phân biệt cảnh ngày với cảnh đêm/kinh dị/buồn.
> - Cần nới lại thành **2 nhóm rõ ràng**:
>   1. **Cảnh ngày / đời thường:** sáng trong, tươi rực, không mù xám.
>   2. **Cảnh đêm / buồn / căng thẳng:** **cho phép nền và kẻ bí ẩn tối sâu (50–75% khung hình)** và đổi mạnh tông màu (xanh tím lạnh, vàng cam sâu, xám bão) để ra đúng không khí — chỉ giữ nguyên luật **mặt nhân vật chính luôn đủ sáng để rõ biểu cảm**.

---

## Checklist ghi chỉ đạo ánh sáng trong file đạo diễn
1. Mỗi đoạn bối cảnh ghi rõ thuộc **1 trong 5 bộ không khí** trên (ví dụ: *Ngoài trời nắng đẹp*, *Trong nhà đèn vàng ấm*, *Phòng ngủ đêm xanh tím lạnh*, *Trong tủ áo đỏ sẫm*).
2. Ghi rõ **nguồn sáng chính** nằm ở đâu (nắng chéo, đèn trần, đèn tường vàng, đèn bàn, hay ánh hắt từ phép/bảng LED).
3. Nếu là cảnh tối/kinh dị, ghi rõ: **nhân vật chính có ánh dịu soi rõ mặt**, còn **nhân vật bí ẩn để tối mặt + viền sáng vai/đầu**.
