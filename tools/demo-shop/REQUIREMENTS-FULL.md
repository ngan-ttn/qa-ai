# Demo Shop - Tài liệu yêu cầu đầy đủ

## 1. Mục đích và phạm vi

Tài liệu mô tả sản phẩm Demo Shop (web demo chạy local, dữ liệu giả) theo từng màn hình: thành phần giao diện, yêu cầu chức năng, thông báo, luồng, và các điểm **chưa được quy định**.

Tài liệu này **không thêm yêu cầu mới**. Mọi yêu cầu có ID `DEMO-R1` đến `DEMO-R7` lấy nguyên văn ý từ `REQUIREMENTS.md` (nguồn yêu cầu chính thức của demo). Những gì `REQUIREMENTS.md` chưa quy định được ghi ở mục 6 dưới dạng câu hỏi mở, **không có Expected Result** cho tới khi có người có thẩm quyền trả lời. `REQUIREMENTS.md` được giữ nguyên.

Phạm vi: màn hình Cart và Login. Ngoài phạm vi: thanh toán, đăng ký, quản lý tài khoản, lưu dữ liệu giữa các lần tải trang.

### Quy ước phân loại thông tin

| Nhãn | Ý nghĩa |
|---|---|
| **Yêu cầu** | Ghi trực tiếp trong `REQUIREMENTS.md` (ID `DEMO-R*`) |
| **Hệ quả** | Suy ra bắt buộc từ yêu cầu; không thể sai nếu yêu cầu đúng |
| **Giao diện** | Thành phần nhìn thấy trên màn hình, ghi lại để mô tả; không phải yêu cầu |
| **Câu hỏi mở** | Chưa có nguồn quy định (ID `DEMO-Q*`); không được dùng làm Expected Result |

## 2. Tổng quan

| Mục | Nội dung |
|---|---|
| Sản phẩm | Demo Shop (local demo, dữ liệu giả) |
| Màn hình | Cart, Login (chuyển bằng thanh điều hướng `Cart` / `Login`) |
| Hiển thị phiên bản | Thanh điều hướng hiển thị `Demo Shop - build <số build>` |
| Tài khoản demo | Username `demo`, password `Pass@123` (dữ liệu giả, theo `REQUIREMENTS.md`) |

## 3. Màn hình Cart

### 3.1 Thành phần giao diện (Giao diện)

| Thành phần | Mô tả |
|---|---|
| Dòng sản phẩm | `Notebook ($100.00 each)` kèm nút giảm (`-`) và nút tăng (`+`) số lượng, và số lượng hiện tại |
| Ô nhập voucher | Ô văn bản, placeholder `Voucher code` |
| Nút `Apply` | Áp mã đã nhập |
| Vùng thông báo | Hiện kết quả của thao tác áp voucher |
| Tổng tiền | Ba dòng `Subtotal`, `Discount`, `Total` |

### 3.2 Yêu cầu chức năng

| ID | Loại | Yêu cầu |
|---|---|---|
| DEMO-R1 | Yêu cầu | Mã voucher không phân biệt chữ hoa, chữ thường. `SAVE10`, `save10` và `Save10` là cùng một voucher. |
| DEMO-R2 | Yêu cầu | Voucher hợp lệ: `SAVE10` giảm 10% trên subtotal; `FLAT150` giảm $150.00. Áp thành công hiện `Voucher applied: <code>`; mã không có trong danh sách hiện `Invalid voucher code`. |
| DEMO-R3 | Yêu cầu | Mỗi đơn chỉ áp được một voucher. Áp voucher thứ hai (cùng mã hoặc mã khác) hiện `A voucher is already applied` và giữ nguyên tổng tiền. |
| DEMO-R4 | Yêu cầu | Tổng tiền của đơn không bao giờ thấp hơn $0.00. |
| DEMO-R5 | Yêu cầu | Trên màn hình hẹp hơn 480 px, nút `Apply` luôn hiển thị đầy đủ và bấm được. |

### 3.3 Thông báo của màn hình Cart (theo DEMO-R2, DEMO-R3)

| Tình huống | Thông báo |
|---|---|
| Áp voucher hợp lệ thành công | `Voucher applied: <code>` |
| Mã không có trong danh sách voucher hợp lệ | `Invalid voucher code` |
| Áp thêm voucher khi đơn đã có voucher | `A voucher is already applied` |

## 4. Màn hình Login

### 4.1 Thành phần giao diện (Giao diện)

| Thành phần | Mô tả |
|---|---|
| Ô `Username` | Ô văn bản, placeholder `Username` |
| Ô `Password` | Ô mật khẩu, placeholder `Password` |
| Nút `Sign in` | Gửi thông tin đăng nhập |
| Vùng thông báo | Hiện kết quả đăng nhập |

### 4.2 Yêu cầu chức năng

| ID | Loại | Yêu cầu |
|---|---|---|
| DEMO-R6 | Yêu cầu | Đăng nhập thất bại hiện cùng một thông báo `Invalid username or password`, dù username không tồn tại hay password sai. |
| DEMO-R7 | Yêu cầu | Sau 3 lần đăng nhập thất bại liên tiếp của tài khoản, tài khoản bị khoá: lần thử kế tiếp, kể cả với password đúng, hiện `Account locked`. Đăng nhập thành công sẽ đặt lại bộ đếm số lần thất bại. |

### 4.3 Thông báo của màn hình Login

| Tình huống | Thông báo | Nguồn |
|---|---|---|
| Username không tồn tại hoặc password sai | `Invalid username or password` | DEMO-R6 |
| Thử tiếp sau 3 lần thất bại liên tiếp | `Account locked` | DEMO-R7 |

## 5. Truy vết yêu cầu

| Yêu cầu | Màn hình | Ticket đã log trên Jira KAN (tham khảo) |
|---|---|---|
| DEMO-R1 | Cart | KAN-5 |
| DEMO-R2 | Cart | - |
| DEMO-R3 | Cart | KAN-5 |
| DEMO-R4 | Cart | KAN-6 |
| DEMO-R5 | Cart | KAN-7 |
| DEMO-R6 | Login | - |
| DEMO-R7 | Login | - |
| DEMO-Q1 | Cart | KAN-8 (Waiting to Confirm) |

## 6. Câu hỏi mở (chưa quy định, cần xác nhận từ stakeholder)

Các mục dưới đây **không có Expected Result**. Không dùng chúng làm cơ sở PASS hoặc FAIL cho tới khi được trả lời và chuyển thành yêu cầu có ID `DEMO-R*`.

| ID | Màn hình | Câu hỏi | Ghi chú |
|---|---|---|---|
| DEMO-Q1 | Cart | Có số lượng tối đa cho mỗi sản phẩm không? Nếu có, là bao nhiêu và giỏ hàng hiện gì khi chạm giới hạn (thông báo, nút `+` bị khoá, hay không có gì)? | `REQUIREMENTS.md` ghi rõ nhóm điều khiển số lượng là chưa quy định. Đang chờ xác nhận ở KAN-8. |
| DEMO-Q2 | Cart | Số lượng có giới hạn dưới không (ví dụ không giảm xuống dưới 1)? | Chưa quy định. |
| DEMO-Q3 | Cart | Khi tổng bị giới hạn ở $0.00 (DEMO-R4), dòng `Discount` hiển thị số tiền giảm danh nghĩa của voucher hay số tiền thực tế đã trừ? | DEMO-R4 chỉ quy định tổng tiền. |
| DEMO-Q4 | Cart | Nếu đã áp voucher rồi thay đổi số lượng, giảm giá có được tính lại theo subtotal mới không? | Chưa quy định. |
| DEMO-Q5 | Cart | Khi nhập mã không có trong danh sách trong lúc đơn đã có voucher, thông báo nào được ưu tiên: `Invalid voucher code` hay `A voucher is already applied`? | DEMO-R2 và DEMO-R3 chưa quy định thứ tự kiểm tra. |
| DEMO-Q6 | Cart | Ô voucher để trống rồi bấm `Apply`, hoặc mã có khoảng trắng đầu và cuối, thì xử lý thế nào? | Chưa quy định. |
| DEMO-Q7 | Login | Tài khoản bị khoá trong bao lâu và mở khoá bằng cách nào? | `REQUIREMENTS.md` ghi rõ thời gian khoá là chưa quy định. |
| DEMO-Q8 | Login | Khi username không tồn tại, các lần thất bại có tính vào bộ đếm khoá không, và `Account locked` có hiện cho username không tồn tại không? | DEMO-R7 chỉ nói về "tài khoản". |
| DEMO-Q9 | Login | Đăng nhập thành công hiện thông báo gì, và chuyển tới đâu? | DEMO-R7 chỉ nói bộ đếm được đặt lại. |
| DEMO-Q10 | Cả hai | Trạng thái giỏ hàng, voucher và bộ đếm thất bại có phải giữ lại sau khi tải lại trang không? | Chưa quy định. |
| DEMO-Q11 | Cả hai | Trình duyệt và độ rộng màn hình tối thiểu nào được hỗ trợ ngoài ngưỡng 480 px của DEMO-R5? | Chưa quy định. |

## 7. Giả định và giới hạn

- Dữ liệu (sản phẩm, giá, voucher, tài khoản) là dữ liệu giả của môi trường demo.
- Tài liệu này không mô tả cách hệ thống triển khai (lưu trữ, bộ đếm, cơ chế khoá). Các cơ chế đó chưa được quy định.
- Khi một câu hỏi mở được trả lời, thêm yêu cầu vào `REQUIREMENTS.md` với ID `DEMO-R*` mới, rồi cập nhật tài liệu này; đừng tự điền Expected Result trước đó.
