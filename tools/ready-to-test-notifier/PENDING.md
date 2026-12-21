# Pending Items - QC Ticket Automation

Các phần chưa làm vì chưa có thông tin hoặc chưa kết nối Jira / OpenProject. Cập nhật file này khi làm xong hoặc khi có thêm thông tin.

Last updated: 2026-12-21

Liên quan: `tools/ready-to-test-notifier/` (job nhắc + dashboard), `workflows/ticket-intake`, `workflows/bug-verification`, `workflows/bug-logging`, `.agent/rules/bug-ticket-conventions.md`, `.agent/rules/export-conventions.md`.

---

## 1. Thông tin cần bổ sung

| # | Thông tin | Dùng cho | Trạng thái |
|---|---|---|---|
| 1 | Jira: base URL, email, API token (hoặc PAT) và `JIRA_AUTH_MODE` | Job nhắc, log bug, verify bug | Chưa có |
| 2 | OpenProject: base URL, API key | Job nhắc, log bug, verify bug | Chưa có |
| 3 | Tên status chính xác "Ready to test" trong từng project/tool | Lọc ticket của job nhắc | Chưa xác nhận (đang dùng `Ready to test`) |
| 4 | Tên hiển thị assignee `Ngan Nguyen` khớp với Jira / OP | Lọc ticket của job nhắc | Chưa xác nhận |
| 5 | Tên status PASS (verified / done) của từng project | Chuyển status sau verify PASS | Chưa có |
| 6 | Project dùng `Fail` hay `Re-Open` khi verify FAIL | Chuyển status sau verify FAIL | Chưa có |
| 7 | Danh sách label theo từng project/tool | Gán label khi log bug | Chưa có (đang để trống) |
| 8 | Cách lưu Layer (FE/BE) và Platform (WEB/MB): custom field, label hay trong body | Log bug | Chưa có |
| 9 | Bảng map priority: `Critical / High / Medium / Low` sang priority của tracker (Jira và OP có thể đặt tên khác) | Log bug | Chưa có |
| 10 | Cách set Reporter = `Ngan Nguyen` (Jira cần account của user, có thể mặc định là người tạo) | Log bug | Chưa có |
| 11 | Markup mà tracker hỗ trợ cho chữ xanh/đỏ và nhúng ảnh trong comment | Comment verify | Chưa xác nhận |
| 12 | Cách agent truy cập tracker để tạo ticket / comment / đính kèm / chuyển status (MCP, API hay công cụ khác) | Log bug, verify bug | Chưa có |

## 2. Việc cần làm khi có kết nối

### 2.1 Job nhắc Ready to test

1. Điền `tools/ready-to-test-notifier/.env` (mục 1, dòng 1-2).
2. Chạy `python poll.py --dry-run` và kiểm tra: lấy đúng ticket, đúng status, đúng assignee, link mở được.
3. Kiểm tra endpoint Jira (JQL search mới và bản legacy fallback) và bộ lọc OP trên instance thật.
4. Chạy `install_task.ps1` để cài task 5 phút (chưa cài).
5. Kiểm tra toast hiện khi máy ở trạng thái thật (khóa màn hình, chưa mở app), và mỗi ticket chỉ báo 1 lần.
6. Bỏ cảnh báo thiếu credential trên dashboard sau khi kết nối thành công.

### 2.2 Log bug thật (`/log-bug`)

1. Thử tạo 1 ticket ở project test, không dùng project thật.
2. Kiểm tra title và body đúng template, Reporter, Priority đã map, Layer, Platform, Labels (nếu có).
3. Kiểm tra duplicate chỉ xét các tham chiếu người dùng đưa, không tự bịa.
4. Xác nhận kết quả `Logged` / `Draft` / `Blocked` ghi đúng.

### 2.3 Verify bug thật (`/verify-bug`)

1. Thử trên 1 ticket test: comment có title màu xanh/đỏ, bảng `STT | Scenario | Evidence | Status`, mỗi scenario có evidence riêng trong ô Evidence.
2. Kiểm tra đính kèm ảnh/video/file và nhúng ảnh trong comment hiển thị đúng.
3. Kiểm tra chuyển status: all PASS thì sang PASS, có FAIL thì sang `Fail` hoặc `Re-Open`. Status không tồn tại hoặc mơ hồ thì phải hỏi, không đoán.
4. Kiểm tra `confirm-bug` và `Blocked` không chuyển status.

## 3. Dashboard QC (đã xong phase 1)

Đã xong: phase 1 (inbox, Copy ID, Copy link) và báo cáo test case (số TC theo status, bug theo priority/status, đọc từ file Excel export). Chưa làm:

| Phase | Nội dung |
|---|---|
| 2 | Trạng thái job và log: lần quét cuối, kết quả, lỗi, tình trạng task 5 phút |
| 3 | Phân loại Task / Bug, trạng thái bàn giao cho agent |
| 4 | Lịch sử verify (ticket, kết quả PASS/FAIL, ngày, evidence) |
| 5 | Bộ lọc và ghi chú |

Nên làm sau khi job chạy thật với dữ liệu từ tracker.

## 4. Việc kỹ thuật nhỏ

- Khởi động lại dashboard server sau mỗi lần đổi `serve.py` hoặc `testcase_report.py`.
- Báo cáo test case chỉ đọc file Excel; khi có Jira/OP, cân nhắc đối chiếu BUG ID với trạng thái bug thật trên tracker (hiện lấy theo cột Bug Status do QC điền).
- Thư mục `.agent/` đồng bộ thủ công với root: sau mỗi lần sửa workflow/template/rule phải copy lại và chạy `validate_structure.py`, `validate_links.py`.
- Trang demo verify nằm ngoài repo, có thể xóa: `C:\Users\ngan.nguyen\AppData\Local\Temp\qa-ai-demo\`.
