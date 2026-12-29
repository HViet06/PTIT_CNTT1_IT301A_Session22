
# PHÂN TÍCH VÀ THIẾT KẾ: LỌC SẢN PHẨM THEO GIÁ NGUYỄN KIM

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem danh mục | Không có | Danh sách sản phẩm theo giá, mã và tổng số sản phẩm | Không có |
| Lọc trong khoảng | Giá từ, giá đến | Danh sách có giá từ low đến high, bao gồm cả hai đầu | Khoảng ngược báo lỗi |
| Lọc dưới mức giá | Một mức giá | Danh sách có giá nhỏ hơn mức nhập | Giá không hợp lệ báo lỗi |
| Lọc từ mức giá trở lên | Một mức giá | Danh sách có giá lớn hơn hoặc bằng mức nhập | Giá không hợp lệ báo lỗi |
| Gợi ý ngân sách | Ngân sách | Sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách | Không tìm thấy thì in không có |
| Thêm sản phẩm | Giá, mã, tên | Thêm sản phẩm đúng vị trí và thông báo vị trí | Giá, mã trùng hoặc tên không hợp lệ |
| Thoát | Lựa chọn 5 | In tổng số sản phẩm và kết thúc chương trình | Không có |

### Các trường hợp biên

- Giá từ bằng giá đến: chỉ lấy sản phẩm có đúng mức giá đó.
- Giá từ lớn hơn giá đến: báo `Khoảng giá không hợp lệ`.
- Khoảng giá không có sản phẩm: in `Có 0 sản phẩm`.
- Ngân sách nhỏ hơn giá thấp nhất: sản phẩm vừa túi tiền nhất là không có.
- Ngân sách lớn hơn hoặc bằng giá cao nhất: sản phẩm vượt ngân sách là không có.
- Danh mục rỗng: cả hai sản phẩm gợi ý đều không có.
- Mã đã tồn tại: từ chối thêm sản phẩm.
- Mã sai định dạng hoặc tên rỗng, dài hơn 40 ký tự: báo lỗi.
- Giá nhập âm, vượt 200 triệu hoặc không phải số nguyên: báo lỗi.

## 2. Luồng chương trình và menu phụ

### Luồng chương trình chính

1. Khởi tạo danh mục bằng `make_catalog()`.
2. Tạo tập `codes` để lưu các mã sản phẩm đã tồn tại.
3. Hiển thị menu chính.
4. Nhận lựa chọn từ người dùng.
5. Thực hiện chức năng tương ứng:
   - 1: Hiển thị danh mục.
   - 2: Mở menu lọc theo giá.
   - 3: Nhập ngân sách và gọi `suggest()`.
   - 4: Nhập thông tin và gọi `add_product()`.
   - 5: In thông báo và kết thúc.
6. Nếu có lỗi dữ liệu, bắt `ValueError`, in thông báo và tiếp tục chương trình.

### Luồng menu phụ

1. Hiển thị 4 cách lọc.
2. Nhận lựa chọn:
   - 1: Nhập giá từ và giá đến, gọi `in_range()`.
   - 2: Nhập giá, gọi `below()`.
   - 3: Nhập giá, gọi `at_least()`.
   - 4: Quay lại menu chính.
3. Nếu lựa chọn không hợp lệ, in thông báo lỗi.
4. Sau khi xử lý, quay lại menu chính.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Danh mục được sắp xếp theo tuple:

`(giá, mã, tên)`

Sử dụng `bisect_left()` để tìm vị trí chèn của một tuple.

Ví dụ:

`bisect_left(catalog, (3990000,))`

Tuple `(3990000,)` chỉ chứa một phần tử. Khi so sánh tuple trong Python, tuple ngắn hơn sẽ đứng trước tuple dài hơn nếu các phần tử chung bằng nhau.

Do đó:

`(3990000,) < (3990000, "NK1002", "Máy lọc không khí")`

Mốc này tìm được vị trí đầu tiên của nhóm sản phẩm có giá 3.990.000 đồng.

### Các mốc tìm

- Lọc trong khoảng: `start = bisect_left(catalog, (low,))`
- Điểm kết thúc khoảng: `end = bisect_left(catalog, (high + 1,))`
- Lọc dưới mức giá: `end = bisect_left(catalog, (price,))`
- Lọc từ mức giá trở lên: `start = bisect_left(catalog, (price,))`
- Gợi ý ngân sách: `position = bisect_left(catalog, (budget + 1,))`
- Thêm sản phẩm: `position = bisect_left(catalog, (price, code))`

### Bảng vị trí tìm kiếm

Vị trí tính từ 0:

| Mốc giá | Tuple tìm kiếm | Vị trí bisect_left |
|---|---|---:|
| 3.990.000 | `(3990000,)` | 1 |
| 4.000.000 | `(4000000,)` | 3 |
| 8.990.000 | `(8990000,)` | 4 |
| 9.000.000 | `(9000000,)` | 6 |

Giải thích:

- Vị trí 1: bắt đầu nhóm hai sản phẩm giá 3.990.000.
- Vị trí 3: không có sản phẩm giá 4.000.000 nên nằm trước sản phẩm giá 6.490.000.
- Vị trí 4: bắt đầu nhóm hai sản phẩm giá 8.990.000.
- Vị trí 6: không có sản phẩm giá 9.000.000 nên nằm trước sản phẩm giá 12.990.000.

## 4. Mốc "giá đến + 1"

Yêu cầu lọc khoảng bao gồm cả hai đầu:

`low <= giá <= high`

Ta tìm vị trí bắt đầu bằng:

`start = bisect_left(catalog, (low,))`

Để lấy hết sản phẩm có giá bằng `high`, cần tìm vị trí đầu tiên có giá lớn hơn `high`.

Vì giá là số nguyên nên giá nhỏ nhất lớn hơn `high` chính là `high + 1`.

Do đó:

`end = bisect_left(catalog, (high + 1,))`

Kết quả:

`catalog[start:end]`

Không dùng trực tiếp:

`bisect_right(catalog, (high,))`

Vì tuple `(high,)` ngắn hơn mọi tuple sản phẩm cùng giá. `bisect_right()` với mốc này không cho vị trí sau nhóm sản phẩm cùng giá như mong muốn.

Sử dụng `high + 1` với `bisect_left()` giúp lấy đủ sản phẩm bằng giá đến.

## 5. Big-O

Gọi:

- n là tổng số sản phẩm.
- k là số sản phẩm trong kết quả truy vấn.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Tìm vị trí bằng bisect_left | O(log n) | Tìm kiếm nhị phân |
| Lọc trong khoảng | O(log n + k) | Hai lần tìm kiếm và tạo lát cắt |
| Lọc dưới mức giá | O(log n + k) | Tìm vị trí và tạo lát cắt |
| Lọc từ mức giá trở lên | O(log n + k) | Tìm vị trí và tạo lát cắt |
| Gợi ý ngân sách | O(log n) | Tìm một vị trí, truy cập phần tử hai bên |
| Thêm sản phẩm | O(n) | Tìm vị trí O(log n), chèn list O(n) |

Các hàm lọc và gợi ý không sử dụng vòng lặp `for` hoặc `while`.

Với danh mục 100.000 sản phẩm, tìm kiếm nhị phân chỉ cần khoảng log2(100000) bước, tương đương khoảng 17 bước so sánh.

Vì vậy, các truy vấn không cần duyệt toàn bộ danh mục.
