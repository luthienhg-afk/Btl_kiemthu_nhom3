# Tuần 11 – Nhóm N03 (A2) – Swag Labs Android

Bộ mã chuyển đổi POM từ 27 test pytest trong Tuần 6–10. Đây là bản triển khai để chạy trên máy nhóm, chưa được xác nhận bằng thiết bị Android.

## 1. Chuẩn bị trên Windows
- Khởi động Android Emulator, cài Swag Labs (`com.swaglabsmobileapp`), mở Appium Server tại `http://127.0.0.1:4723`.
- Kiểm tra `adb devices`, `appium driver list --installed` (cần UiAutomator2).
- Dùng môi trường Python cũ của nhóm. Trong `Tuần11/code` chạy:

```powershell
python -m pip install -r requirements.txt
adb devices
$env:ANDROID_UDID = 'emulator-5554'  # thay theo adb devices nếu khác
python -m pytest --collect-only -q
python -m pytest tests/test_login.py -v -s
```

Nếu server/device khác, đặt `APPIUM_SERVER_URL`, `ANDROID_DEVICE_NAME`, `ANDROID_UDID`. Không cần sửa locator nếu bản app giống T6–T10.

## 2. Chạy từng nhóm
```powershell
python -m pytest tests/test_cart.py -v -s
python -m pytest tests/test_reset_app.py -v -s
python -m pytest tests/test_logout.py -v -s
python -m pytest tests/test_quick_login.py -v -s
python -m pytest tests/test_app_lifecycle.py -v -s
```

## 3. Chạy 3 lần và lưu HTML riêng
```powershell
powershell -ExecutionPolicy Bypass -File .\run_3_times.ps1
```
Hoặc tự chạy 3 lần, đặt `$env:TEST_RUN_ID` riêng mỗi lần:
```powershell
$env:TEST_RUN_ID = 'run_01'
python -m pytest --html=reports/run_01.html --self-contained-html
$env:TEST_RUN_ID = 'run_02'
python -m pytest --html=reports/run_02.html --self-contained-html
$env:TEST_RUN_ID = 'run_03'
python -m pytest --html=reports/run_03.html --self-contained-html
```
Script lưu HTML/summary trong thư mục thời gian ở `code/reports/` và ảnh trong `code/screenshots/`. Chỉ kết luận ổn định nếu cả 3 báo cáo đủ 27 PASS, không FAIL/ERROR/SKIP/XFAIL. Mọi lỗi thực tế phải giữ trong báo cáo, không đổi kỳ vọng tùy tiện.

## 4. Demo FAIL của T8 (không chạy trong bộ ổn định)
```powershell
$env:TEST_RUN_ID = 'demo_fail'
python -m pytest demo/test_intentional_failure.py -v -s --html=reports/demo_fail.html --self-contained-html
```
Demo dự kiến FAIL để minh họa hook chụp ảnh; không phải báo cáo ổn định.

## 5. Lưu ý khi kiểm thử
- T7 noReset: tạo session đăng nhập rồi kết nối lại bằng noReset=True; nếu ứng dụng không giữ login thì đây là FAIL cần phân tích, không tự chuyển xfail.
- T7 giữ kỳ vọng nguồn: sau terminate/activate, giỏ trống. Nếu thực tế khác, đối chiếu yêu cầu trước khi sửa test.
- T6 kéo-thả: dùng ActionChains và dragGesture dự phòng như mã nguồn; kiểm tra locator/viewport nếu thất bại. T9 scrollGesture trả True nghĩa là còn cuộn tiếp được, điều kiện giữ từ bài cũ.
- T9 chỉ có login problem_user bằng nhập dữ liệu trong nguồn; chưa thêm thao tác nút quick-login chưa được xác minh.
- T10 dùng các SystemUI ID của bài cũ, có thể khác Android. Nếu lỗi, kiểm tra Appium Inspector.
- Báo cáo HTML chưa có sẵn vì phải được tạo khi chạy thật; bảng test case và ghi chú chưa điền kết quả.

## 6. Nộp bài
Từ thư mục gốc repository, kiểm tra nhánh week-11 rồi chỉ add Tuần11:
```powershell
git branch --show-current
git add "Tuần11/"
git status
git commit -m "Hoan thanh bai tap Tuan 11 - Nhom N03"
git push origin week-11
```
Không add ZIP hoặc thư mục các tuần khác.
