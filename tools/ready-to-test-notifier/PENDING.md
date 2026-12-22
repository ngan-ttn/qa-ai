# Pending Items - QC Ticket Automation

Các phần chưa làm vì chưa có thông tin hoặc chưa kết nối Jira / OpenProject. Cập nhật file này khi làm xong hoặc khi có thêm thông tin.

Last updated: 2026-12-21

Liên quan: `tools/ready-to-test-notifier/` (job nhắc + dashboard), `workflows/ticket-intake`, `workflows/bug-verification`, `workflows/bug-logging`, `.agent/rules/bug-ticket-conventions.md`, `.agent/rules/export-conventions.md`.

---

## 0. Đã xong

- Jira Cloud `https://ngan1998tl.atlassian.net` kết nối được từ job nhắc (token trong `.env`, base URL trong `config.json`, cả hai không bị commit).
- Status `Ready to Test` đã xác nhận trên project `KAN`; job quét tìm thấy `KAN-1` và dashboard hiển thị đúng.
- `tools/jira-client/jira.py` đã làm và kiểm tra thật trên KAN: đọc (`whoami`, `project`, `get`, `search`, `transitions`) và ghi (tạo Bug, đính kèm ảnh, comment bảng, chuyển status). Ticket test: `KAN-4` (Bug, đã qua Reopened rồi Done, 2 comment verify, 7 file đính kèm; có thể xóa).
- Task Windows `QA-AI Ready to Test Notifier` đã cài, chạy mỗi 5 phút bằng `pythonw.exe` (không nháy console); log ở `state/poll.log`. Kiểm tra nhanh bằng `status_task.ps1`.
- Ảnh nhúng trực tiếp trong mô tả và comment Jira (`![alt](attachment:file)`), có lệnh `edit-comment`. Video nhúng được trong mô tả và comment (rộng 100% khung chứa, khung 16:9); mp4 AV1 không có preview, nên dùng mp4 H.264.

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
| 1 | Atlassian MCP: đăng nhập xong vẫn bị `401 after successful authentication` (log Cursor, đã thử nhiều lần, kể cả chọn đúng site `ngan1998tl`, tắt plugin và chỉ giữ một mục trong `mcp.json`). Cần kiểm tra Rovo MCP đã bật ở https://admin.atlassian.com. Không bắt buộc vì đã có `tools/jira-client` | User (tùy chọn) | Tạm gác |
| 2 | Thêm issue type `Bug` vào project KAN | User | Xong |
| 3 | Status sau verify cho KAN: PASS → `Done`, FAIL → `Reopened` | User | Xong |
| 4 | Cách lưu Layer (FE/BE) và Platform (WEB/MB): gắn label `FE`/`BE`, `WEB`/`MB` ở Details (Jira KAN không có field riêng); Ticket Fields không ghi lại trong mô tả | User | Xong |
| 5 | Reporter: linh hoạt, là tài khoản của chính QC trên tracker (`Ngan Nguyen` hoặc `Ngân Nguyễn` tùy project); không ép một cách viết | User | Xong |
| 6 | Xem `KAN-4` trên Jira: ảnh nhúng trực tiếp trong mô tả và trong ô Evidence của bảng comment | User | Xong (ảnh hiển thị được; video chưa test) |
| 8 | Label `QC`, `Test` từng thấy trên `KAN-4` rồi mất: do người dùng thao tác tay (lỡ xóa), không phải automation rule | User | Xong (không cần xử lý) |
| 7 | OpenProject: base URL và API key (nếu dùng) | User | Chưa có |

## 4. Việc kiểm tra thật (qua `tools/jira-client`, ghi cần người dùng cho phép)

Chưa có project thật: dùng môi trường demo `tools/demo-shop/` (app có 7 bug cài sẵn, 3 build, yêu cầu riêng và bộ case L1-L7, V1-V8 có đáp án trong `SCENARIOS.md`). Đã dựng và kiểm tra hành vi từng build; chưa chạy các case. Jira KAN được phép tạo ticket demo tiền tố `[Local demo]`.

### 4.1 Job nhắc Ready to test

1. Toast cho một ticket mới chạy qua `pythonw`: đã kiểm tra thật với KAN-3 (toast hiện "Ready to test: KAN-3", lần quét sau `new=0`, không báo lại). Xong.
2. Còn lại: toast khi khóa màn hình.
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
| 3 | Phân loại Task / Bug (đã hiện nhãn loại ticket ở Inbox); còn: trạng thái bàn giao cho agent |
| 4 | Lịch sử verify (ticket, kết quả PASS/FAIL, ngày, evidence) |
| 5 | Bộ lọc và ghi chú |

Nên làm sau khi log bug và verify bug chạy thật trên Jira.

## 6. Việc kỹ thuật nhỏ

- Dashboard server tự bật khi đăng nhập Windows (task `QA-AI QC Dashboard`, cài bằng `install_dashboard_task.ps1`). Khởi động lại task sau mỗi lần đổi `serve.py` hoặc `testcase_report.py`.
- Chi tiết bug của một FRS có nhiều file test case có thể hiện dòng bug cũ trùng Test Case ID (số tổng không bị ảnh hưởng).
- Báo cáo test case chỉ đọc file Excel; khi có Jira, cân nhắc đối chiếu BUG ID với trạng thái bug thật trên tracker (hiện lấy theo cột Bug Status do QC điền).
- Thư mục `.agent/` đồng bộ thủ công với root: sau mỗi lần sửa workflow/template/rule phải copy lại và chạy `validate_structure.py`, `validate_links.py`.
- Thư mục demo verify nằm ngoài repo, có thể xóa: `C:\Users\ngan.nguyen\AppData\Local\Temp\qa-ai-demo\`.
