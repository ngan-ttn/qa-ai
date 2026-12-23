# Ready to test notifier

Local job for the ticket-intake waiting step: when Jira or OpenProject has a ticket in status `Ready to test` assigned to `Ngan Nguyen`, send a Windows toast and refresh the local QC dashboard.

The job is designed to run every 5 minutes. Each matching ticket is notified once. If the ticket later leaves that status or assignee and then matches again, it is notified again.

This tool is operational helper code. It does not change canonical QA-AI skills or workflows.

Jira and OpenProject are not connected yet. Keep the files in place and fill credentials later.

## Dashboard

Phase 1 dashboard is a local inbox. It shows ticket source, key, title, status, assignee, link, and notify time. Use **Copy ID** or **Copy link**, then paste into the agent chat.

The list comes from the last scan, and the scheduled job scans every 5 minutes. **Làm mới** on the inbox tab runs a scan right away (the same scan as the job: it updates the list and sends a toast for new tickets), so the list is current when you press it. A lock file (`state/scan.lock`) keeps the scheduled job and the button from scanning at the same time; the job skips its run when a scan is already running. On the report tab the button only reloads the workbooks.

Start the dashboard:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_dashboard.ps1
```

Or:

```powershell
python .\dashboard\serve.py
```

Then open [http://127.0.0.1:8765](http://127.0.0.1:8765).

To have the dashboard start by itself when you log on to Windows (so the link always opens), install the autostart task. It uses `pythonw.exe`, so no console window stays open:

```powershell
powershell -ExecutionPolicy Bypass -File .\install_dashboard_task.ps1
powershell -ExecutionPolicy Bypass -File .\uninstall_dashboard_task.ps1   # remove it
```

The task is named `QA-AI QC Dashboard`. Restart it after changing `serve.py` or `testcase_report.py`: `Stop-ScheduledTask` then `Start-ScheduledTask` with that name.

Until Jira/OpenProject credentials are filled, the dashboard still opens and shows an empty inbox plus the missing-credential state.

To preview the inbox with 2 local sample tickets:

```powershell
python .\poll.py --sample
```

## Test report (theo dự án và FRS)

Dashboard có hai tab: **Ticket chờ test** (inbox) và **Báo cáo test**.

Tab **Báo cáo test** đi từ tổng quan xuống chi tiết:

1. **Tất cả dự án:** số test case theo status (`PASS` / `FAIL` / `NOT RUN` / `PENDING`), donut tỷ lệ, bug theo priority (`Critical` / `High` / `Medium` / `Low`) và theo status (`Open` / `In Progress` / `Ready to Test` / `Done`), bảng mỗi dự án một dòng.
2. **Bấm một dự án** (hoặc chọn ở ô **Dự án**): các số liệu trên chuyển sang dự án đó, bảng liệt kê các FRS của dự án.
3. **Bấm một FRS:** số liệu của FRS đó, file FRS nguồn, danh sách file test case, test case có bug, và test case `FAIL` chưa có `BUG ID`.

Đường dẫn phía trên (Tất cả dự án › dự án › FRS) dùng để quay lại. Dự án và lựa chọn **Gồm file mẫu** được nhớ trong trình duyệt.

Quy tắc dữ liệu:

- Một dự án có nhiều FRS (mỗi FRS là một feature trong `workspace/projects/<project>/features/<feature>`). Một FRS có thể có nhiều file test case.
- Nguồn: file Excel export, đọc sheet `Test Cases` (không cần Excel, không cần thêm thư viện). Dashboard quét `workspace/projects/*/features/*/exports/**/*.xlsx` và cấu trúc phẳng `workspace/projects/*/TestCase/<ticket>/*.xlsx` (dự án Demo; mỗi thư mục ticket là một module, nguồn là `Requirement/<ticket>/<ticket>.md`). File test case được đặt tên theo FRS; khi một FRS có nhiều version thì mỗi file gắn version, bắt đầu từ `v1.0`. Tổng bug là số `BUG ID` khác nhau (không phải số test case có `BUG ID`): nhiều test case cùng ghi `KAN-8` thì chỉ tính 1 bug; một ô có thể ghi nhiều ID cách nhau bằng `;`, `,` hoặc khoảng trắng; ID không phân biệt hoa thường. Priority và status của bug lấy từ dòng đầu tiên có giá trị. Danh sách "Test case có bug" vẫn liệt kê từng test case. Sheet `Report Test Case` trong Excel vẫn đếm theo dòng.
- Mỗi FRS cộng dồn **tất cả** file `.xlsx` test case của feature đó. Nếu cùng một Test Case ID xuất hiện ở nhiều file trong cùng FRS thì chỉ tính một lần (file sửa gần nhất được ưu tiên) và dashboard báo số dòng trùng.
- File có chữ `sample`, `demo`, `example`, `template` trong tên không được tính vào dự án thật. Ô **Gồm file mẫu** thêm nhóm "Mẫu" (chỉ file `shared/templates/export/Test-Cases.example.xlsx`), kèm cảnh báo là chưa phải kết quả thật.
- File chưa có cột `Status` vẫn được tính vào tổng số test case, phần status hiện là `Chưa ghi`. Giá trị lạ hoặc để trống được đếm riêng, không bị bỏ sót.
- Kết quả được ghi trong `Test-Cases.md` (mục `## Execution History`, mỗi lần chạy một dòng, ngày `mm/dd/yyyy`), file Excel chỉ hiển thị kết quả mới nhất của từng test case (cột `Status`, `Execution Date`, `BUG ID`, `Note`). Ghi kết quả bằng `scripts/export/record_execution.py`, script này cũng xuất lại Excel. Đừng gõ kết quả vào Excel vì lần xuất sau sẽ ghi đè. Một `BUG ID` đã gắn với test case thì được giữ khi chạy lại (kể cả khi PASS sau khi fix). Priority và status của bug (Bug, Task, Story) nằm trong mục `## Bug Tracking` của `Test-Cases.md`, mỗi ticket một dòng, và được đồng bộ từ Jira bằng `python scripts/export/sync_bugs.py <Test-Cases.md>` (status Jira được quy đổi: To Do / Waiting to Confirm / Reopened = Open; In Progress / In Review = In Progress; Ready to Test = Ready to Test; Done = Done). Dashboard tự đọc lại sau tối đa 15 giây hoặc khi bấm **Làm mới**.

API: `GET /api/overview?samples=1|0` (số liệu theo dự án và FRS), `GET /api/testcases?file=<id>` (chi tiết một file, chỉ nhận file nằm trong danh sách đã quét).

## Files to fill later

Edit `.env` in this folder:

- `JIRA_BASE_URL`
- `JIRA_EMAIL`
- `JIRA_API_TOKEN`
- `JIRA_AUTH_MODE` (`cloud` or `pat`)
- `OPENPROJECT_BASE_URL`
- `OPENPROJECT_API_KEY`

Optional: edit `config.json` if the real status or assignee name is different.

Until those values are filled, `python .\poll.py --dry-run` skips both trackers and exits cleanly.

## After credentials are filled

1. Dry-run the scan:

```powershell
python .\poll.py --dry-run
```

2. Install the 5-minute Windows task:

```powershell
powershell -ExecutionPolicy Bypass -File .\install_task.ps1
```

The scheduled task runs only while this Windows user is logged on, because the notification is a local toast.

## Check the task

```powershell
powershell -ExecutionPolicy Bypass -File .\status_task.ps1
```

Shows the task state, last run, last result (0 = OK), next run, and the last lines of `state\poll.log`. It exits with code 2 when the last result is not 0. When querying the task by hand, use the exact task name `QA-AI Ready to Test Notifier` (no wildcard).

## Matching rules

- Status name: `Ready to test`
- Assignee display name: `Ngan Nguyen` by default; set `assignee_name` in `config.json` to the name used on the project (for example `Ngân Nguyễn`)
- Trackers: Jira and OpenProject, all projects visible to the API account

## Stop

```powershell
powershell -ExecutionPolicy Bypass -File .\uninstall_task.ps1
```

## Pending

Các phần chưa làm (chờ thông tin / kết nối Jira, OpenProject): xem [PENDING.md](PENDING.md).
