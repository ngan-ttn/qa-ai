# Jira client for QA-AI agents

Công cụ nhỏ (Python, không cần cài thêm thư viện) để agent làm việc với Jira Cloud khi không có Atlassian MCP: đọc ticket, tạo bug, comment kèm bảng và ảnh, đính kèm file, chuyển status.

Dùng cho `workflows/bug-logging` và `workflows/bug-verification`. Công cụ chỉ thực hiện thao tác; quy tắc nội dung (title, body, priority, comment verify) vẫn theo workflow và `.agent/rules/bug-ticket-conventions.md`.

## Cấu hình

Dùng chung với `tools/ready-to-test-notifier`:

- `tools/ready-to-test-notifier/.env`: `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_AUTH_MODE` (không commit).
- URL Jira: `JIRA_BASE_URL` hoặc `jira.base_url` trong `tools/ready-to-test-notifier/config.json` (không commit).
- Đổi file `.env` bằng biến môi trường `JIRA_ENV_FILE`.

Công cụ không in credential.

## An toàn: ghi phải có `--yes`

Các lệnh ghi (`create`, `edit`, `comment`, `edit-comment`, `attach`, `transition`) mặc định chỉ **in ra những gì sẽ gửi** (dry run). Chỉ khi thêm `--yes` mới gửi thật. Agent chỉ thêm `--yes` sau khi người dùng đã cho phép thao tác đó.

## Lệnh

```powershell
python tools/jira-client/jira.py whoami
python tools/jira-client/jira.py project KAN              # issue type, status, priority của project
python tools/jira-client/jira.py get KAN-1                # đọc ticket (mô tả, comment, file đính kèm)
python tools/jira-client/jira.py search "project = KAN AND status = 'Ready to Test'"
python tools/jira-client/jira.py transitions KAN-1

# Tạo bug (dry run; thêm --yes để tạo thật)
python tools/jira-client/jira.py create --project KAN --type Bug --priority High --layer FE --platform WEB `
  --title "[UAT][My Rewards - Voucher list] - Filter shows wrong country" `
  --body-file bug.md --attach evidence/shot.png

# Tạo subtask dưới một task (dry run; thêm --yes để tạo thật). --parent chỉ dùng với --type Subtask
python tools/jira-client/jira.py create --project KAN --type Subtask --parent KAN-9 --priority Medium --platform WEB `
  --title "Create Testcase" --body-file subtask.md

# Link hai issue (dry run; thêm --yes để tạo thật). Xem các loại link bằng link-types; project KAN có Relates, Blocks, Duplicate, Cloners
python tools/jira-client/jira.py link-types
python tools/jira-client/jira.py link KAN-9 KAN-15 --type Relates

# Sửa ticket đã có: tiêu đề, priority, mô tả, thêm label (dry run; thêm --yes để gửi thật)
python tools/jira-client/jira.py edit KAN-5 --body-file bug.md --add-labels "FE,WEB"

# Comment verify (dry run; thêm --yes để gửi thật)
python tools/jira-client/jira.py comment KAN-5 --body-file verify.md --attach evidence/shot.png

# Sửa comment đã đăng (ví dụ nhúng ảnh vào comment cũ)
python tools/jira-client/jira.py edit-comment KAN-5 <comment-id> --body-file verify.md --yes

# Chuyển status theo tên (phải khớp đúng một status mà Jira đang cho phép)
python tools/jira-client/jira.py transition KAN-5 --to "PASS" --yes
```

## Quy ước

- **Priority bug:** `Critical | High | Medium | Low`, tự map sang Jira: Critical → Highest, High → High, Medium → Medium, Low → Low.
- **Loại issue:** mặc định `Bug`. Nếu project không có loại đó, lệnh dừng và liệt kê các loại có sẵn; không tự đổi sang loại khác.
- **Status:** `transition --to` chỉ chạy khi tên khớp đúng một status. Không khớp thì dừng và liệt kê status có sẵn để hỏi người dùng, không đoán.
- **Ticket fields nằm trong Details, không ghi trong mô tả:** Priority ở field Priority; Platform (`--platform WEB|MB`) bắt buộc; Layer (`--layer FE|BE`) chỉ gắn khi xác định được, không xác định thì bỏ qua `--layer` (không có label Layer). Cả hai được gắn thành label vì Jira KAN không có field riêng; Reporter do Jira đặt là tài khoản gọi API (người tạo). Body gồm Environment, Preconditions, Steps, Actual Result (kèm evidence), Expected Result. Khi log nhiều defect UI đã QC approved trên cùng một màn hình trong một lần chạy, body giữ Environment và Preconditions, rồi dùng bảng `UI Defects` với cột `STT | Screen | Steps/Actual | Expected`.
- **Label khác:** `--labels` chỉ dùng label đã tồn tại.

## Body markdown được hỗ trợ

Tiêu đề `#`, đoạn văn, danh sách `-` và `1.`, bảng `| a | b |`, khối code, `**đậm**`, `` `code` ``, link markdown, `<br>` trong ô bảng. Chữ màu: `[[green:text]]` (xanh), `[[red:text]]` (đỏ), `[[yellow:text]]` (vàng, dùng cho tiêu đề Blocked). Bảng verify `STT | Scenario | Evidence | Status` có độ rộng cột 48 / 340 / 180 / 80 px. Bảng UI defect `STT | Screen | Steps/Actual | Expected` có độ rộng cột 48 / 100 / 280 / 280 px. Jira chỉ áp dụng độ rộng khi mọi cột đều có `colwidth` lớn hơn 0.

Ví dụ title comment verify:

```
[[green:[QC verification - Status PASS]]]
```

Evidence: đính kèm bằng `--attach` rồi dẫn trong body bằng một link markdown có URL là `attachment:<tên file>` (ví dụ tên file `shot.png` thì URL là `attachment:shot.png`); công cụ đổi thành link tới file đã upload (mở được khi đã đăng nhập Jira). Thêm dấu `!` ngay trước link đó (cú pháp ảnh của markdown) thì ảnh/video được **nhúng hiển thị ngay** trong mô tả hoặc comment, kể cả trong ô Evidence của bảng; không có `!` thì chỉ là link. File phải có trên ticket (vừa `--attach` hoặc đã upload trước). Video (`.mp4`, `.webm`, `.mov`, `.m4v`) dùng cùng cú pháp; công cụ nhúng video rộng 100% khung chứa (mô tả, comment, danh sách) với tỉ lệ 16:9 (video dọc hoặc tỉ lệ khác sẽ có viền). Không dùng bố cục wide vì nó tràn ra khỏi danh sách và bị thanh sidebar của Jira che mất một phần. Phần xem trước phụ thuộc codec: mp4 AV1 (quay bằng Chrome DevTools) báo "Preview unavailable", nên dùng mp4 H.264; nếu không xem trước được thì vẫn tải về xem từ mục Attachments.

## Mã thoát

`0` thành công (kể cả dry run). `2` lỗi có thông báo rõ (thiếu credential, loại issue không có, status không khớp, HTTP lỗi).
