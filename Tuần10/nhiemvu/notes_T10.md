# T10 – A2: Chạy nền, mở lại & thanh thông báo

## 1. Mục tiêu

Tìm hiểu và thực hành kiểm thử chức năng chạy nền, mở lại ứng dụng và thao tác với thanh thông báo trên ứng dụng Swag Labs (Android) bằng Appium, đồng thời tìm hiểu cách kết nối Remote WebDriver và sử dụng Explicit Waits trong kiểm thử tự động. Kiểm tra khả năng duy trì trạng thái đăng nhập, màn hình hiện tại và khả năng tương tác của ứng dụng sau khi chuyển đổi trạng thái.

## 2. Phân công nhiệm vụ

### 2.1. Linh

- Tìm hiểu mục 5.1: Explicit Waits.
- Trình bày khái niệm chờ tường minh và cách sử dụng `WebDriverWait`, `until()` và `expected_conditions`.
- Tìm hiểu cách chờ ứng dụng chuyển sang trạng thái chạy nền và trở lại trạng thái Foreground.
- Xây dựng danh sách 8 test case, xác định các bước thực hiện và kết quả mong đợi cho từng test case.
- Tổng hợp ví dụ áp dụng Explicit Waits khi kiểm tra màn hình sản phẩm và thanh thông báo.

### 2.2. MAnh

- Phụ trách làm slide thuyết trình.
- Tổng hợp nội dung mục 7.19 và 5.1 từ các thành viên.
- Trình bày quy trình đưa ứng dụng xuống nền, mở lại ứng dụng, mở và đóng thanh thông báo.
- Tổng hợp danh sách test case, kết quả kiểm thử thực tế và ảnh minh chứng do các thành viên cung cấp.
- Hoàn thiện slide, kiểm tra nội dung và hình thức trình bày.

### 2.3. Đức

- Tìm hiểu mục 7.19: Remote WebDriver.
- Trình bày cách kết nối Python với Appium Server và thiết bị Android bằng `webdriver.Remote()`.
- Tìm hiểu các trạng thái ứng dụng và cách sử dụng `background_app()`, `query_app_state()` và `activate_app()`.
- Tìm hiểu thuộc tính `current_activity` và các hàm `open_notifications()`, `back()`.
- Hỗ trợ chuẩn bị môi trường kiểm thử, xác định locator bằng Appium Inspector và kiểm tra kết quả chạy trên Android.

### 2.4. Đăng

- Phụ trách chính việc xây dựng code demo và code kiểm thử tự động trên Swag Labs Android.
- Viết file `test_10.py` để trình diễn trực tiếp các thao tác Appium.
- Viết file `test_app_lifecycle.py` gồm 8 test case kiểm thử bằng pytest.
- Thiết lập kết nối Remote WebDriver và thực hiện đăng nhập bằng tài khoản `standard_user`.
- Kiểm tra trạng thái ứng dụng trước và sau khi chạy nền bằng `background_app()` và `query_app_state()`.
- Mở lại ứng dụng bằng `activate_app()`, so sánh `current_activity` và kiểm tra khả năng duy trì phiên đăng nhập.
- Thực hiện mở và đóng thanh thông báo bằng `open_notifications()` và `back()`.
- Kiểm tra khả năng tương tác với sản phẩm sau khi đóng thanh thông báo, áp dụng Explicit Waits và `assert`.
- Chạy chương trình demo và pytest, chụp ảnh minh chứng, kiểm tra kết quả và tổng hợp code.
- Khắc phục lỗi chuẩn bị môi trường của TC07 và TC08 bằng cách khôi phục trạng thái thiết bị trước và sau mỗi test case; chạy lại toàn bộ 8 test case.

## 3. Phạm vi thực hiện

- Ứng dụng: Swag Labs trên Android.
- Chức năng chính: Chạy nền, mở lại ứng dụng và thao tác với thanh thông báo.
- Màn hình: Toàn ứng dụng; sử dụng màn hình đăng nhập, danh sách sản phẩm (Products), chi tiết sản phẩm và thanh thông báo Android để minh họa kiểm thử.
- Nội dung tìm hiểu:
  - Mục 7.19: Remote WebDriver.
  - Mục 5.1: Explicit Waits.
- Công cụ và thư viện: Appium, Python, pytest, Selenium.
- Các thao tác và chức năng minh họa:
  - Đăng nhập bằng tài khoản `standard_user`.
  - Kiểm tra trạng thái ban đầu của ứng dụng (Foreground).
  - Đưa ứng dụng xuống nền (Background) và kiểm tra trạng thái.
  - Mở lại ứng dụng và kiểm tra trạng thái Foreground.
  - So sánh Activity trước và sau khi mở lại ứng dụng.
  - Kiểm tra khả năng duy trì phiên đăng nhập và màn hình sản phẩm.
  - Mở và đóng thanh thông báo Android.
  - Kiểm tra khả năng tương tác với sản phẩm sau khi đóng thanh thông báo.
  - Chụp ảnh màn hình làm minh chứng kiểm thử.

## 4. Các kỹ thuật cần minh họa

- `webdriver.Remote()`: Thiết lập kết nối giữa chương trình Python và Appium Server để điều khiển thiết bị Android.
- `background_app(-1)`: Đưa ứng dụng xuống nền và không tự động mở lại.
- `query_app_state(package_name)`: Kiểm tra trạng thái ứng dụng, trong đó trạng thái `3` là Background và `4` là Foreground trên Android.
- `activate_app(package_name)`: Mở hoặc đưa ứng dụng trở lại Foreground.
- `driver.current_activity`: Lấy tên Activity Android hiện tại để đối chiếu trước và sau khi mở lại ứng dụng; kết hợp kiểm tra phần tử giao diện để xác nhận màn hình.
- `open_notifications()`: Mở thanh thông báo Android.
- `back()`: Thực hiện thao tác quay lại, sử dụng để đóng thanh thông báo.
- `WebDriverWait` và `until()`: Chờ ứng dụng đạt trạng thái mong đợi hoặc điều kiện kiểm thử được đáp ứng.
- `expected_conditions`: Chờ phần tử hiển thị, biến mất hoặc có thể tương tác.
- `click()`: Kiểm tra khả năng tương tác với sản phẩm sau khi đóng thanh thông báo.
- `driver.save_screenshot(filename)`: Chụp và lưu ảnh màn hình làm minh chứng.
- `pytest.fixture`: Khởi tạo, chuẩn bị trạng thái và đóng Appium driver phục vụ từng test case độc lập.
- `restore_device()`: Hàm hỗ trợ do nhóm xây dựng để đóng thanh thông báo còn mở và khôi phục trạng thái ứng dụng trước và sau mỗi test case, tránh ảnh hưởng giữa các lần kiểm thử.
- `assert`: Kiểm tra điều kiện và xác định kết quả đạt hoặc không đạt của test case.

## 5. Kết quả kiểm thử

### 5.1. Chạy chương trình demo

Lệnh chạy:

`python test_10.py`

Kết quả ghi nhận:
- Trạng thái ban đầu: `4` (Foreground).
- Đưa ứng dụng xuống nền: PASS.
- Mở lại ứng dụng: PASS.
- Ứng dụng giữ nguyên màn hình: PASS.
- Mở thanh thông báo: PASS.
- Đóng thanh thông báo: PASS.
- Ứng dụng hoạt động bình thường: PASS.
- Kết quả kiểm thử T10: PASS.
- Chương trình demo in 6 thông báo PASS và kết luận tổng thể PASS; không báo cáo số lượng test case độc lập như pytest.

### 5.2. Kiểm thử bằng pytest

Lệnh chạy:

`python -m pytest -v -s test_app_lifecycle.py`

Kết quả ghi nhận sau khi sửa lỗi và chạy lại:
- Tổng số test case: 8.
- Passed: 8.
- Failed: 0.
- Errors: 0.
- Tỷ lệ đạt: 100%.
- Thời gian chạy: 175.98 giây (pytest hiển thị 0:02:55).
- Tài khoản kiểm thử: `standard_user`.
- Sản phẩm được chọn trong TC08: `Sauce Labs Backpack`.
- Trạng thái ứng dụng sau khi đóng thanh thông báo trong TC08: `4` (Foreground).
- Các test case Passed:
  - `test_tc01_initial_app_state`: Kiểm tra trạng thái ban đầu.
  - `test_tc02_background_app`: Đưa ứng dụng xuống nền.
  - `test_tc03_activate_app`: Mở lại ứng dụng.
  - `test_tc04_compare_activity`: So sánh Activity trước và sau khi mở lại.
  - `test_tc05_preserve_login_session`: Kiểm tra duy trì phiên đăng nhập.
  - `test_tc06_open_notifications`: Mở thanh thông báo.
  - `test_tc07_close_notifications`: Đóng thanh thông báo.
  - `test_tc08_interact_after_notifications`: Tương tác với sản phẩm sau khi đóng thanh thông báo.

Lỗi phát sinh và cách khắc phục:
- Lần chạy ban đầu: 6 Passed, 0 Failed, 2 Errors; thời gian 171.39 giây.
- TC07 và TC08 gặp `TimeoutException` tại bước chuẩn bị đăng nhập, do không tìm thấy ô Username. Đây là lỗi setup kiểm thử, chưa phải lỗi chức năng của Swag Labs.
- Nguyên nhân nghi ngờ: thanh thông báo Android còn mở sau TC06, ảnh hưởng đến test case tiếp theo.
- Khắc phục: bổ sung `restore_device()` trước và sau mỗi test case, lưu ảnh minh chứng trước khi dọn dẹp trạng thái thiết bị.
- Sau khi chạy lại: 8/8 test case PASS, không còn lỗi setup.

### 5.3. Ảnh minh chứng

- Ảnh kết quả chương trình demo: Terminal hiển thị `KET QUA KIEM THU T10: PASS`.
- Ảnh kết quả pytest: Terminal hiển thị `8 passed in 175.98s (0:02:55)`.
- Chương trình pytest được cấu hình lưu ảnh trong thư mục `screenshots/` cùng cấp với file code:
  - `tc01_initial_state.png`: Màn hình ứng dụng ban đầu.
  - `tc02_background.png`: Ứng dụng chạy nền.
  - `tc03_foreground.png`: Ứng dụng được mở lại.
  - `tc04_activity.png`: Màn hình sau khi mở lại (đối chiếu với Activity trong log).
  - `tc05_login_session.png`: Màn hình sản phẩm sau khi mở lại.
  - `tc06_notifications.png`: Thanh thông báo Android.
  - `tc07_after_back.png`: Màn hình sau khi đóng thanh thông báo.
  - `tc08_product_detail.png`: Màn hình chi tiết sản phẩm sau khi tương tác (đã ghi nhận đường dẫn lưu trong ảnh terminal lần chạy cuối).
- Cần đối chiếu ảnh thực tế trong thư mục `screenshots/` trước khi đưa vào slide hoặc báo cáo. Tên ảnh do chương trình demo lưu (nếu có) chưa được xác nhận.
