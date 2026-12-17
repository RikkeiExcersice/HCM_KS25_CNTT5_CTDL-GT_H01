# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:*Nguyễn Trọng Khang*
- **Lớp:*HCM_KS25_CNTT5*
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):*Gemini*
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:*https://share.gemini.google/YCduwvYEi5BJ*

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.04s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng| |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Đúng| |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới |Đúng | |
| TH4. Mã bảo hành không có trong hàng |Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |o(n) |Trong trường hợp xấu nhất (node nằm ở cuối hàng hoặc không tồn tại), phải duyệt tuần tự qua toàn bộ n node từ head đến tail. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | o(1)|Chỉ cần thực hiện một số phép gán con trỏ cố định để nối tắt node đứng trước với node đứng sau, cập nhật head/tail nếu cần và giảm _size. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp xấu nhất của cả roi_hang vẫn là O(n). Dù danh sách liên kết đôi có con trỏ prev giúp thao tác gỡ node thuận tiện hơn (vẫn là O(1)), bước tìm kiếm node theo giá trị value vẫn bắt buộc phải duyệt tuần tự qua tối đa n phần tử nên tổng độ phức tạp là O(n) + O(1) = O(n).
