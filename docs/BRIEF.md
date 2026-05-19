# 💡 BRIEF: dailytaskmanager

**Ngày tạo:** 2026-05-19
**Trạng thái:** Brainstorming Complete

---

## 1. VẤN ĐỀ CẦN GIẢI QUYẾT
Người dùng cần một hệ thống quản lý công việc hằng ngày tập trung vào **thời gian hoàn thành** và **áp lực công việc** để tránh bị ngộp trong quá nhiều đầu việc.

## 2. GIẢI PHÁP ĐỀ XUẤT
Một Web App quản lý task với cơ chế đếm ngược và nhắc nhở thông minh dựa trên 2 cấp độ thời gian khắc nghiệt: 1-2 tiếng và 3-5 tiếng.

## 3. ĐỐI TƯỢNG SỬ DỤNG
- Người bận rộn cần quản lý thời gian thực.
- Nhân viên văn phòng thường xuyên nhận task đột xuất (cần kéo thả linh hoạt).

## 4. TÍNH NĂNG

### 🚀 MVP (Bắt buộc có):
- [ ] **Bảng điều khiển (Dashboard)**: Giao diện kéo thả (Drag-and-drop) để phân loại task giữa các cột: *Không gấp*, *Cần ưu tiên*, *Cần làm ngay*.
- [ ] **Cơ chế thời gian**: 
    - Task "Cần làm ngay": Deadline 1-2h.
    - Task "Cần ưu tiên": Deadline 3-5h.
- [ ] **Đồng hồ đếm ngược (Countdown)**: Hiển thị trực quan cho các task đang ở trạng thái gấp (dưới 2 tiếng).
- [ ] **Nhắc nhở (Reminder)**: Thông báo nếu task "Cần làm ngay" vẫn chưa xong sau 1 tiếng.
- [ ] **Báo cáo cuối ngày**: Thống kê số lượng việc "Gấp" đã hoàn thành trong ngày.

### 🎁 Phase 2 (Làm sau):
- [ ] **Âm thanh cảnh báo**: Tiếng tíc tắc hoặc chuông báo khi sắp hết giờ.

### 💭 Backlog (Cân nhắc):
- [ ] Đồng bộ hóa Cloud để dùng trên nhiều máy tính.
- [ ] Chế độ Dark Mode tập trung cao độ.

## 5. ƯỚC TÍNH SƠ BỘ
- **Độ phức tạp:** Trung bình (Cần xử lý logic Drag-and-drop và tính toán thời gian thực chính xác).
- **Rủi ro:** Thông báo trình duyệt có thể bị chặn bởi User, cần xin quyền (Permission).

## 6. BƯỚC TIẾP THEO
→ Chạy `/plan` để thiết kế Database và UI chi tiết.
