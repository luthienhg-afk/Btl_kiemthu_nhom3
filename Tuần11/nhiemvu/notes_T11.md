# T11 – A2: Page Object Model & kiểm thử tổng hợp

## 1. Mục tiêu
Tổ chức lại mã kiểm thử Swag Labs Android từ T6–T10 theo POM; tái sử dụng locator, BasePage, LoginPage và fixture. Chạy cùng bộ test 3 lần liên tiếp, xuất pytest-html.

## 2. Phân công nhiệm vụ (đề xuất)
### 2.1. Linh
- Rà soát test case T6–T7, đối chiếu Page Object và kết quả mong đợi.
- Kiểm tra bảng truy vết, các điều kiện tiên quyết và dữ liệu kiểm thử.
### 2.2. Mai Anh
- Tìm hiểu POM, fixture, explicit wait; rà soát T8–T9 và cơ chế chụp ảnh.
- Làm slide và tổng hợp kết quả 3 lần chạy thực tế.
### 2.3. Đức
- Rà soát AppPage và 8 test T10; kiểm tra môi trường Appium/Android.
- Hỗ trợ chạy kiểm thử, thu thập báo cáo và đối chiếu trạng thái ứng dụng.
### 2.4. Đăng
- Code chính: locators, BasePage, LoginPage, các Page Object, fixture, pytest và tích hợp toàn bộ 27 test.
- Sửa lỗi phát sinh, chạy lại toàn bộ bộ kiểm thử và quản lý nhánh week-11.

## 3. Phạm vi
Đăng nhập standard_user, T6 giỏ hàng/kéo thả/xóa, T7 reset/vòng đời/noReset, T8 logout/ngoại lệ, T9 problem_user/thông tin/cuộn/ảnh, T10 chạy nền/mở lại/thanh thông báo.

## 4. Kỹ thuật
POM, locator tập trung, WebDriverWait, pytest fixture, pytest.raises, ActionChains, mobile gestures, screenshot, pytest-html. Test case độc lập; hook lưu ảnh lỗi và fixture lưu trạng thái cuối trước khi dọn thiết bị.

## 5. Kết quả kiểm thử (chưa chạy trên Android)
| Lần | Tổng dự kiến | Passed | Failed | Errors | Skip/Xfail | Báo cáo |
|---|---:|---|---|---|---|---|
| 1 | 27 | Chưa chạy | — | — | — | run_01.html |
| 2 | 27 | Chưa chạy | — | — | — | run_02.html |
| 3 | 27 | Chưa chạy | — | — | — | run_03.html |

Mục tiêu: 27 passed, 0 failed, 0 errors, 0 skip/xfail mỗi lần. Điền kết quả thực tế; nếu sửa code, chạy lại 3 lần. Không sử dụng kết quả tuần cũ thay kết quả Tuần 11.

## 6. Các điểm thay đổi cần xác minh
- T6: mỗi test tự chuẩn bị giỏ, không phụ thuộc thứ tự. T7: noReset được kiểm tra qua hai session, bỏ xfail cũ do từng XPASS; cần chạy để xác minh. T8: menu không tồn tại được kiểm tra bằng pytest.raises trong suite chính, bản cố ý FAIL lưu trong demo. StaleElement là mô phỏng như nguồn, không phải lỗi stale thực tế. T9: giữ kiểm thử problem_user bằng nhập thông tin như mã gốc, chưa có locator cho nút quick login riêng. T10: giữ 8 test và dọn notification shade trước/sau từng session.
