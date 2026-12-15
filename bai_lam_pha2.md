# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Thú cưng rời hàng chờ

> Chấm trực tiếp trên file petjoy/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file petjoy/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
$ python -m pytest -q test_roi_hang.py
..                                                                                                                                     [100%]
2 passed in 0.05s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
$ python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("PJ-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PJ-111, thú cưng đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PJ-111, PJ-222, PJ-333; thú cưng cuối rời hàng, sau đó thêm PJ-444
   roi_hang trả True; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PJ-444: to_list() = ['PJ-111', 'PJ-222', 'PJ-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PJ-111, PJ-222; gọi roi_hang("PJ-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
Trường hợp	Đúng/Sai	Nếu Sai
TH1	         Đúng	    Không có
TH2	         Đúng	    Không có
TH3	         Đúng	    Không có
TH4          Đúng	    Không có
### b) Độ phức tạp của roi_hang

Bước	                        Độ phức tạp	                    Lý do
Tìm node có giá trị value	    O(n)	                    Phải duyệt tối đa n node để tìm giá trị cần xóa.
Gỡ node khỏi hàng	            O(1)	                    Chỉ cần cập nhật các con trỏ, không cần duyệt danh sách.

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là O(n). Vì danh sách liên kết đôi giúp xóa node nhanh hơn nhờ có con trỏ prev, nhưng vẫn phải duyệt danh sách để tìm node có giá trị cần xóa.
