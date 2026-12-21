# Pending Items - QC Ticket Automation

Các phần chưa làm vì chưa có thông tin hoặc chưa kết nối Jira / OpenProject. Cập nhật file này khi làm xong hoặc khi có thêm thông tin.

Last updated: 2026-12-21

Liên quan: `tools/ready-to-test-notifier/` (job nhắc + dashboard), `workflows/ticket-intake`, `workflows/bug-verification`, `workflows/bug-logging`, `.agent/rules/bug-ticket-conventions.md`, `.agent/rules/export-conventions.md`.

---

## 0. Đã xong

- Jira Cloud `https://ngan1998tl.atlassian.net` kết nối được từ job nhắc (token trong `.env`, base URL trong `config.json`, cả hai không bị commit).
- Status `Ready to Test` đã xác nhận trên project `KAN`; job quét tìm thấy `KAN-1` và dashboard hiển thị đúng.
- `tools/jira-client/jira.py` đã làm và kiểm tra thật trên KAN: đọc (`whoami`, `project`, `get`, `search`, `transitions`) và ghi (tạo Bug, đính kèm ảnh, comment bảng, chuyển status). Ticket test: `KAN-4` (Bug, đã qua Reopened rồi Done, 2 comment verify, 7 file đính kèm; có thể xóa).
- Task Windows `QA-AI Ready to Test Notifier` đã cài, chạy mỗi 5 phút bằng `pythonw.exe` (không nháy console); log ở `state/poll.log`.

## 1. Kết quả đọc Jira project KAN (2026-12-21, chỉ đọc)

| Mục | Giá trị |
|---|---|
| Project | `KAN` "TEST QA_AI", team-managed |
| Issue type | Epic, Subtask, Bug, Story, Task (đã thêm Bug) |
| Status | To Do, In Progress, In Review, Ready to Test, Reopened, Done (không có status tên PASS) |
| Priority | Highest, High, Medium, Low, Lowest |
| Label | Chưa có label nào |
| Field Layer / Platform | Không có field riêng (có Labels, Priority, Reporter, Attachment, Description) |
| Tài khoản | `Ngân Nguyễn` (Reporter mặc định là người tạo) |
| Assignee trong `config.json` | `Ngan Nguyen` vẫn khớp được `Ngân Nguyễn` qua user search; đổi sang `Ngân Nguyễn` nếu job bỏ sót ticket |

## 2. Quyết định đã chốt

| Mục | Quyết định |
|---|---|
| Agent truy cập Jira | Ban đầu chọn Atlassian MCP, nhưng đăng nhập bị 401 (xem mục 3). Đang dùng `tools/jira-client/jira.py` (Jira REST + token trong `.env`), ghi phải có `--yes` |
| Loại issue khi log bug | Người dùng thêm loại **Bug** vào project KAN; agent tạo Bug |
| Map priority | Critical → Highest, High → High, Medium → Medium, Low → Low |
| Status sau verify (project KAN) | Tất cả scenario PASS → `Done`; có FAIL → `Reopened` |

## 3. Việc chờ người dùng / còn thiếu

| # | Việc | Ai | Trạng thái |
|---|---|---|---|
| 1 | Atlassian MCP: đăng nhập xong vẫn bị `401 after successful authentication` (log Cursor, đã thử nhiều lần, kể cả chọn đúng site `ngan1998tl`). Cần kiểm tra Rovo MCP đã bật ở https://admin.atlassian.com. Không bắt buộc vì đã có `tools/jira-client` | User (tùy chọn) | Tạm gác |
| 2 | Thêm issue type `Bug` vào project KAN | User | Xong |
| 3 | Status sau verify cho KAN: PASS → `Done`, FAIL → `Reopened` | User | Xong |
| 4 | Cách lưu Layer (FE/BE) và Platform (WEB/MB): hiện không có field riêng, đề xuất ghi trong body ticket; label chỉ dùng khi đã tồn tại | User xác nhận | Chưa chốt |
| 5 | Cách set Reporter = `Ngan Nguyen` (Jira mặc định là người tạo, tức chính tài khoản `Ngân Nguyễn`) | User xác nhận | Chưa chốt |
| 6 | Xem `KAN-4` trên Jira: chữ xanh/đỏ, bảng, link evidence hiển thị đúng; ảnh hiện là link tới file đính kèm (chưa nhúng inline) | User xem giúp | Đã gửi, chờ xác nhận hiển thị |
| 8 | `KAN-4` tự có label `QC`, `Test` dù không truyền label: kiểm tra có automation rule trên Jira đang gắn label không | User | Chưa rõ |
| 7 | OpenProject: base URL và API key (nếu dùng) | User | Chưa có |

## 4. Việc kiểm tra thật (qua `tools/jira-client`, ghi cần người dùng cho phép)

### 4.1 Job nhắc Ready to test

1. Toast cho một ticket mới chạy qua `pythonw` (chuyển ticket mới sang Ready to Test và assign cho QC).
2. Toast khi khóa màn hình, và mỗi ticket chỉ báo 1 lần.
3. Kiểm tra bộ lọc OpenProject trên instance thật (nếu dùng).
4. Bỏ cảnh báo thiếu credential trên dashboard sau khi cả hai tracker kết nối (hiện Jira đã ổn).

### 4.2 Log bug thật (`/log-bug`)

Đã thử 1 vòng với `KAN-4`; còn lại kiểm tra bằng bug thật từ hình/test thật.

1. Thử tạo 1 Bug ở `KAN` (project test) - đã làm với KAN-4.
2. Kiểm tra title và body đúng template, Reporter, Priority đã map, Layer, Platform (trong body), Labels (nếu có).
3. Kiểm tra duplicate chỉ xét các tham chiếu người dùng đưa, không tự bịa.
4. Xác nhận kết quả `Logged` / `Draft` / `Blocked` ghi đúng và ảnh đính kèm vào Actual Result.

### 4.3 Verify bug thật (`/verify-bug`)

1. Thử trên 1 ticket test: comment có title màu xanh/đỏ, bảng `STT | Scenario | Evidence | Status`, mỗi scenario có evidence riêng trong ô Evidence.
2. Kiểm tra đính kèm ảnh/video/file và nhúng ảnh trong comment hiển thị đúng.
3. Kiểm tra chuyển status: all PASS thì sang `PASS`, có FAIL thì sang `Fail` hoặc `Re-Open`. Status không tồn tại hoặc mơ hồ thì phải hỏi, không đoán.
4. Kiểm tra `confirm-bug` và `Blocked` không chuyển status.

## 5. Dashboard QC

Đã xong: tab Ticket chờ test (inbox, Copy ID, Copy link) và tab Báo cáo test (theo dự án và FRS: số TC theo status, bug theo priority/status, chi tiết bug, đọc từ file Excel export). Chưa làm:

| Phase | Nội dung |
|---|---|
| 2 | Trạng thái job và log: lần quét cuối, kết quả, lỗi, tình trạng task 5 phút |
| 3 | Phân loại Task / Bug, trạng thái bàn giao cho agent |
| 4 | Lịch sử verify (ticket, kết quả PASS/FAIL, ngày, evidence) |
| 5 | Bộ lọc và ghi chú |

Nên làm sau khi log bug và verify bug chạy thật trên Jira.

## 6. Việc kỹ thuật nhỏ

- Khởi động lại dashboard server sau mỗi lần đổi `serve.py` hoặc `testcase_report.py`.
- Chi tiết bug của một FRS có nhiều file test case có thể hiện dòng bug cũ trùng Test Case ID (số tổng không bị ảnh hưởng).
- Báo cáo test case chỉ đọc file Excel; khi có Jira, cân nhắc đối chiếu BUG ID với trạng thái bug thật trên tracker (hiện lấy theo cột Bug Status do QC điền).
- Thư mục `.agent/` đồng bộ thủ công với root: sau mỗi lần sửa workflow/template/rule phải copy lại và chạy `validate_structure.py`, `validate_links.py`.
- Thư mục demo verify nằm ngoài repo, có thể xóa: `C:\Users\ngan.nguyen\AppData\Local\Temp\qa-ai-demo\`.
