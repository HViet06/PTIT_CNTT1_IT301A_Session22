
# PHÂN TÍCH VÀ THIẾT KẾ: SAO KÊ BIDV

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem sao kê | Không có | In toàn bộ giao dịch theo ngày và thứ tự phát sinh | Sổ rỗng thì không có dòng giao dịch |
| Thêm giao dịch | Ngày, số tiền, nội dung | Tạo mã GD mới, chèn đúng vị trí và in vị trí từ 0 | Ngày sai, tiền sai hoặc nội dung sai |
| Tra khoảng ngày | Ngày bắt đầu, ngày kết thúc | In giao dịch và tổng tiền vào, tiền ra | Ngày sai hoặc khoảng ngược |
| Đo so sánh | Không có | In thời gian duyệt cả sổ và bisect với ba kích thước | Không có |
| Thoát | Lựa chọn 5 | In số giao dịch hiện có và kết thúc | Không có |

### Các trường hợp biên

- Khoảng 01/12 đến 05/12: lấy đủ 6 giao dịch.
- Khoảng 05/12 đến 05/12: lấy đủ 3 giao dịch ngày 05.
- Khoảng 06/12 đến 07/12: không có giao dịch, tổng tiền vào và tiền ra đều bằng 0.
- Khoảng tháng 11: không có giao dịch.
- Sổ rỗng: truy vấn trả danh sách rỗng và tổng bằng 0.
- Ngày bắt đầu lớn hơn ngày kết thúc: báo lỗi khoảng ngày không hợp lệ.
- Ngày sai định dạng: báo lỗi ngày.
- Thêm giao dịch ngày cũ: chèn vào đúng vị trí, không làm thay đổi thứ tự giao dịch cùng ngày.
- Số tiền bằng 0, không phải số nguyên hoặc vượt giới hạn: báo lỗi.
- Nội dung rỗng hoặc dài hơn 30 ký tự: báo lỗi.
- Thao tác thêm thất bại: không thêm dữ liệu và không tăng mã giao dịch.

## 2. Luồng chương trình

### Khởi tạo

1. Gọi `make_rows()` để tạo dữ liệu mẫu.
2. Tạo đối tượng `Statement`.
3. Khởi tạo `rows` và `dates`.
4. Khởi tạo mã giao dịch tiếp theo.

### Xem sao kê

1. Lấy toàn bộ `statement.rows`.
2. In ngày, mã, số tiền và nội dung.

### Thêm giao dịch

1. Nhập ngày, số tiền và nội dung.
2. Kiểm tra ngày bằng `check_date()`.
3. Kiểm tra số tiền là số nguyên khác 0 và nằm trong giới hạn.
4. Kiểm tra nội dung có từ 1 đến 30 ký tự.
5. Tìm vị trí chèn bằng `bisect_right()`.
6. Chèn giao dịch vào `rows`.
7. Chèn ngày tương ứng vào `dates`.
8. Tăng số mã giao dịch.
9. In mã và vị trí vừa thêm.

### Tra theo khoảng ngày

1. Nhập ngày bắt đầu và ngày kết thúc.
2. Kiểm tra hai ngày.
3. Kiểm tra khoảng ngày hợp lệ.
4. Dùng `bounds()` tìm hai vị trí.
5. Lấy giao dịch bằng lát cắt.
6. Tính tổng tiền vào và tiền ra.
7. In kết quả và số lượng giao dịch.

### Đo so sánh

1. Tạo dữ liệu giả với 20.000, 40.000 và 80.000 giao dịch.
2. Tạo 200 khoảng ngày ngẫu nhiên.
3. Đo thời gian `period_scan`.
4. Đo thời gian `bounds` thông qua `period()`.
5. In bảng kết quả thời gian.

## 3. Chọn bisect_left / bisect_right; bảng hai mốc

Danh sách `dates` được sắp xếp tăng dần theo ngày.

### Tìm khoảng ngày

Vị trí đầu tiên có ngày lớn hơn hoặc bằng ngày bắt đầu:

`left = bisect_left(dates, start)`

Vị trí đầu tiên có ngày lớn hơn ngày kết thúc:

`right = bisect_right(dates, end)`

Lấy kết quả:

`rows[left:right]`

Sử dụng `bisect_left` ở đầu khoảng để không bỏ sót giao dịch đầu tiên trong ngày bắt đầu.

Sử dụng `bisect_right` ở cuối khoảng để lấy toàn bộ giao dịch trong ngày kết thúc.

### Thêm giao dịch

Sử dụng:

`position = bisect_right(dates, date)`

`bisect_right` trả về vị trí sau tất cả ngày bằng ngày cần thêm.

Do đó, giao dịch mới luôn đứng sau các giao dịch đã có cùng ngày, giữ nguyên thứ tự phát sinh.

### Bảng vị trí hai mốc

Vị trí tính từ 0.

| Khoảng ngày | Mốc đầu (bisect_left) | Mốc cuối (bisect_right) | Số giao dịch |
|---|---:|---:|---:|
| 01/12 đến 05/12 | 0 | 6 | 6 |
| 05/12 đến 05/12 | 3 | 6 | 3 |
| 06/12 đến 07/12 | 6 | 6 | 0 |
| 01/11 đến 30/11 | 0 | 0 | 0 |

Mốc ngày 05/12 dùng `bisect_right` nên vị trí cuối là 6, bao gồm cả ba giao dịch cùng ngày.

## 4. List dates song song

Không tìm trực tiếp trên `rows` vì mỗi phần tử là tuple gồm ngày, mã, số tiền và nội dung.

Nếu tìm trên `rows`, phải tạo tuple mốc tương thích với cấu trúc dữ liệu hoặc viết cách so sánh phức tạp hơn.

Sử dụng `dates` riêng giúp:

- Tìm kiếm trực tiếp trên chuỗi ngày.
- Dùng `bisect_left` và `bisect_right` đơn giản.
- Giữ thứ tự giao dịch cùng ngày.
- Lấy dữ liệu từ `rows` bằng đúng vị trí tìm được.

Invariant cần duy trì:

`dates[i] == rows[i][0]`

Khi thêm giao dịch phải chèn cùng một vị trí vào cả hai danh sách.

### Chi phí khi thêm

- Tìm vị trí bằng bisect: O(log n).
- Chèn vào `dates`: O(n).
- Chèn vào `rows`: O(n).

Tổng độ phức tạp thêm giao dịch là O(n), vì list phải dịch chuyển các phần tử phía sau vị trí chèn.

Đổi lại, truy vấn khoảng ngày nhanh hơn nhiều.

## 5. Số đo và Big-O

Phiên bản Python: ghi theo kết quả `python --version` trên máy chạy bài.

Máy đo: ghi CPU và RAM của máy thực tế.

Bảng kết quả: chạy chức năng 4 để lấy số đo thực tế.

| n | Duyệt cả sổ (ms) | Bisect (ms) |
|---:|---:|---:|
| 20.000 | Ghi kết quả thực tế | Ghi kết quả thực tế |
| 40.000 | Ghi kết quả thực tế | Ghi kết quả thực tế |
| 80.000 | Ghi kết quả thực tế | Ghi kết quả thực tế |

### Độ phức tạp

Gọi n là số giao dịch và k là số giao dịch tìm được.

| Cách tra | Độ phức tạp | Giải thích |
|---|---|---|
| period_scan | O(n) | Duyệt toàn bộ sổ |
| bounds | O(log n) | Hai lần tìm kiếm nhị phân |
| period dùng bounds | O(log n + k) | Tìm hai mốc và tạo lát cắt |
| Thêm giao dịch | O(n) | Tìm vị trí O(log n), chèn hai list O(n) |

### Nhận xét

Khi số giao dịch tăng gấp đôi:

- `period_scan` cần kiểm tra số phần tử tăng gấp đôi, thời gian thường tăng gần gấp đôi.
- `bounds` chỉ cần thêm khoảng một bước tìm kiếm nhị phân.
- Khi n lớn, bisect tiết kiệm đáng kể thời gian tra cứu.
- Việc sử dụng hai list song song làm tăng chi phí bộ nhớ và chi phí thêm giao dịch, nhưng phù hợp với hệ thống có tần suất tra cứu cao.
