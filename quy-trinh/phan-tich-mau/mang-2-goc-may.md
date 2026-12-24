# Mảng 2 — Quy chuẩn Góc máy & Khung hình dọc (9:16)

*Đúc kết từ bộ 4 clip mẫu (720×1280, 30fps). Đã được chủ kênh duyệt 100%. Dùng làm chuẩn để đạo diễn ghi thông số góc máy, bố cục, hướng lia và tốc độ máy cho đội 3D thi công 1:1.*

---

## 1. Bộ 5 cỡ khung chuẩn (không dùng góc màu mè thừa thãi)

| Cỡ khung | Tỷ trọng | Khi nào dùng | Mô tả dễ hiểu cho đội 3D |
|---|---:|---|---|
| **1. Trung cảnh (nửa người – toàn thân)** | ~45–50% | Chủ lực — mọi câu kể hành động, đi đứng, tương tác 2–3 người | Thấy rõ người chính + tay chân đang làm gì + vật/người đối diện ngay cạnh |
| **2. Cận mặt (từ ngực lên đầu)** | ~20–25% | Ngay khi nhân vật có cảm xúc rõ (sợ, giận, ngỡ ngàng, tủi thân, nảy ra ý tưởng, cười) | Đầu + ngực chiếm phần lớn khung, thấy cực rõ mắt và miệng |
| **3. Cận đồ vật / chi tiết** | ~10–15% | Lời thoại nhắc đích danh vật gì quan trọng (bảng số, tấm ảnh, dòng chữ, ổ khóa, đầu gối băng bó, pha lê...) | Phóng thẳng vào vật đó để người xem nhận ra/đọc được trong 0,5 giây |
| **4. Toàn cảnh rộng** | ~10–15% | Mở đầu clip (`0:00`), mỗi lần sang địa điểm mới, hoặc khoe số đông / quy mô lớn | Thấy trọn bối cảnh (phố, quảng trường, sân trường, ngôi nhà, đồn công an...) |
| **5. Từ trên cao nhìn thẳng xuống** | 1–3 lần/tập | Cần giải thích khoảng cách, vị trí, bố cục không gian mà góc ngang khó hình dung | Nhìn từ đỉnh đầu thẳng xuống như bản đồ (vòng tròn khoảng cách, hành lang 2 bên, cây cầu dài, mở sổ trên bàn, nằm trên giường) |

---

## 2. Luật đóng khung hình dọc 9:16 (tránh vùng chữ phụ đề)
- **Vùng chữ chạy:** cố định quanh **65% – 72% từ trên xuống** (dưới tâm một chút).
- **Vị trí mặt / mắt nhân vật:** luôn nằm ở **1/3 trên (khoảng 25% – 42% từ trên xuống)** → chữ chạy chỉ rơi vào vùng bụng/chân hoặc mặt bàn, **tuyệt đối không che mặt**.
- **Vị trí đồ vật / chữ cần đọc:** luôn đặt gọn trong vùng **20% – 60% từ trên xuống** (nửa trên đến giữa khung), tách hoàn toàn khỏi vùng phụ đề.
- **Độ nét & hậu cảnh:**
  - **Không xóa phông mờ mịt** (`use_dof = False`), mọi thứ phía sau luôn rõ để người xem đọc ngay được bối cảnh.
  - **Không bao giờ lộ nền trống:** góc nào cũng phải có tường, rào, nhà, cây hoặc bầu trời lấp kín từ mép trên xuống mép dưới.

---

## 3. Chuyển động máy quay — **Luật cốt lõi: Không để máy đứng chết một chỗ**
Hơn **95% số cảnh** trong kênh mẫu máy đều nhích nhẹ để hình có sức sống 3D. Chỉ dùng đúng **3 kiểu chuyển động đơn giản**:

1. **Cú máy mở đầu (`0:00`, cảnh #1):** luôn là 1 cú **bay / lướt vào mạnh mẽ** (tiến sâu vào phố, quảng trường, hoặc lướt qua cửa vào phòng) để hút mắt ngay giây đầu tiên.
2. **Nhích 1 hướng êm ái (~75–80% số cảnh toàn tập):**
   - **Phổ biến nhất:** **tiến chậm vào** (gần hơn khoảng **5–15%** trong suốt 1,5 giây) — dùng cho hầu hết cảnh kể chuyện, cảnh cảm xúc, cảnh nhìn đồ vật.
   - **Xen kẽ cho đỡ đơn điệu:** **trượt ngang nhẹ** hoặc **lùi / xoay vòng nhẹ** (chỉ nhích một đoạn ngắn, tốc độ đều, không giật cục).
   - *Lưu ý cảnh có chữ cần đọc:* vẫn nhích tiến **siêu chậm (~2–3%)** để khung hình không bị chết cứng nhưng người xem vẫn đọc rõ chữ.
3. **Bám theo chuyển động / lia nối 2 phía:**
   - Khi nhân vật chạy, đi bộ, ngã → máy di chuyển **bám theo nhịp chuyển động**.
   - Khi so sánh 2 bên đối lập (ví dụ bên này đông – bên kia vắng) → dùng 1 cú **lia ngang nhanh** từ bên này sang bên kia.

---

## 4. Độ cao & độ nghiêng máy (diễn tả tâm lý cực gọn)
- **Mặc định (bình thường):** đặt máy **ngang tầm mắt** hoặc hơi cao hơn đầu một chút, khung thẳng thớm (`0°`).
- **Tạo cảm giác áp đảo / mạnh / to lớn / đáng sợ (hoặc nhìn vật trên cao):** hạ máy **thấp hất lên** (nhân vật phản diện, người lớn đứng trước trẻ nhỏ, bảng hiệu/cần cẩu trên cao).
- **Khoảnh khắc giật mình, nổ, hoảng loạn, nguy hiểm:** nghiêng khung máy nhẹ **5° – 12°** để tạo cảm giác chao đảo, căng thẳng. Hết tình huống nguy hiểm thì trả về thẳng ngay.

---

## 5. Quy tắc nối 2 góc máy liền nhau (cắt liên tục 1,5s mà vẫn mượt mắt)
- **Cấm** đặt 2 cảnh liền nhau trong cùng 1 bối cảnh ở **cùng góc và cùng cỡ người** (gây cảm giác giật hình).
- Chỉ cần xoay vòng **3 cặp nối cơ bản**:
  1. **Rộng ↔ Sát:** từ cảnh rộng 2 người cắt sát thẳng vào mặt hoặc vào đồ vật trên tay (và ngược lại).
  2. **Sau lưng / Qua vai ↔ Trước mặt:** cảnh trước quay từ sau lưng (hoặc qua vai) nhân vật đang mở cửa / nhìn vật → cảnh sau đảo ra trước mặt bắt biểu cảm.
  3. **Người nhìn ↔ Thứ đang nhìn:** nhân vật ngước nhìn → cắt sang vật/người ở hướng đó → cắt quay lại mặt nhân vật phản ứng.

---

## Checklist ghi thông số camera trong file đạo diễn (cho mỗi cảnh)
Mỗi cảnh trong kịch bản phân cảnh phải ghi đủ **5 dòng ngắn gọn** để đội 3D dựng đúng 1:1:
1. **Cỡ khung:** (Toàn cảnh / Trung cảnh / Cận mặt / Cận vật / Từ trên nhìn xuống).
2. **Độ cao & nghiêng:** (Ngang mắt / Hơi cao / Thấp hất lên / Nghiêng 5–12°).
3. **Bố cục trong khung 9:16:** (Mặt/vật chính nằm vùng 25–42% trên; hậu cảnh phía sau là gì để kín khung).
4. **Chuyển động máy & tốc độ:** (Tiến chậm 5–15% / Trượt ngang nhẹ / Lùi nhẹ / Bám theo nhân vật / Bay vào mạnh ở cảnh #1).
5. **Kiểm tra nối với cảnh trước:** (Đã đổi cỡ hoặc đổi chiều nhìn so với cảnh ngay trước chưa?).
