# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem mẫu in | 1 (str) | Danh sách mẫu in | Không |
| Thêm mẫu in | Mẫu in (str) | Đã thêm mẫu | Sai ngoặc, mẫu trống hoặc quá 200 ký tự |
| Kiểm tra đúng/sai | Mẫu in (str) | Hợp lệ | Không hợp lệ |
| Kiểm tra chi tiết | Mẫu in (str) | Hợp lệ | Vị trí và nguyên nhân lỗi |
| Thoát | 4 (str) | Thông báo tạm biệt | Không |
| Menu chính/phụ | Lựa chọn (str) | Thực hiện chức năng | Lựa chọn không hợp lệ |

## 2. Luồng chương trình

Bắt đầu -> Tạo danh sách mẫu in -> Hiển thị menu -> Nhập lựa chọn.

- Chọn 1: Hiển thị danh sách mẫu in.
- Chọn 2: Nhập mẫu, kiểm tra và thêm nếu hợp lệ.
- Chọn 3: Hiển thị menu phụ, nhập mẫu và kiểm tra.
- Chọn 4: Kết thúc chương trình.
- Nhập sai: Thông báo lỗi.

Sau mỗi thao tác, quay lại menu chính cho đến khi chọn 4.

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| Giảm (10%] | ( (6) | [('(', 6)] | Push |
| Giảm (10%] | ] (10) | [('(', 6)] | Không khớp, lỗi vị trí 10 |
| ([)] | ( (1) | [('(', 1)] | Push |
| ([)] | [ (2) | [('(', 1), ('[', 2)] | Push |
| ([)] | ) (3) | [('(', 1), ('[', 2)] | Không khớp, lỗi vị trí 3 |
| ([)] | ] (4) | Không đổi | Không xét vì đã gặp lỗi |

## 4. Big-O, bộ nhớ

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| push() | O(1) | O(1) |
| pop() | O(1) | O(1) |
| peek() | O(1) | O(1) |
| is_empty() | O(1) | O(1) |
| size() | O(1) | O(1) |
| check_template() | O(n) | O(n) |
| is_balanced() | O(n) | O(n) |
| add_template() | O(n) | O(n) |

Trong đó n là độ dài mẫu in.

