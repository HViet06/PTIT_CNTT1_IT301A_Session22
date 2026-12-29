
"""Lọc sản phẩm theo giá của Điện máy Nguyễn Kim.
Danh mục luôn được sắp xếp theo (giá, mã).
Mọi truy vấn sử dụng bisect và lát cắt.
"""

from bisect import bisect_left


def make_catalog():
    """Có sẵn. Dữ liệu mẫu đã xếp theo (giá, mã)."""
    return [
        (2490000, "NK1007", "Nồi chiên không dầu"),
        (3990000, "NK1002", "Máy lọc không khí"),
        (3990000, "NK1005", "Lò vi sóng"),
        (6490000, "NK1001", "Máy giặt 8kg"),
        (8990000, "NK1004", "Tủ lạnh 300L"),
        (8990000, "NK1008", "Điều hòa 1HP"),
        (12990000, "NK1003", "Tivi 55 inch"),
        (24990000, "NK1006", "Laptop văn phòng")
    ]


def money(value):
    """Có sẵn. Định dạng giá tiền."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Kiểm tra và chuyển giá thành số nguyên."""
    value = text.strip().replace(".", "")
    if not value.isdigit() or int(value) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(value)


def in_range(catalog, low, high):
    """Lấy sản phẩm có giá nằm trong khoảng [low, high]."""
    if low > high:
        raise ValueError(
            f"Khoảng giá không hợp lệ: {money(low)} - {money(high)}"
        )
    start = bisect_left(catalog, (low,))
    end = bisect_left(catalog, (high + 1,))
    return catalog[start:end]


def below(catalog, price):
    """Lấy sản phẩm có giá nhỏ hơn price."""
    end = bisect_left(catalog, (price,))
    return catalog[:end]


def at_least(catalog, price):
    """Lấy sản phẩm có giá lớn hơn hoặc bằng price."""
    start = bisect_left(catalog, (price,))
    return catalog[start:]


def suggest(catalog, budget):
    """Tìm sản phẩm vừa túi tiền nhất và sản phẩm rẻ nhất vượt ngân sách."""
    position = bisect_left(catalog, (budget + 1,))
    best = catalog[position - 1] if position > 0 else None
    next_product = catalog[position] if position < len(catalog) else None
    return best, next_product


def add_product(catalog, codes, price_text, code, name):
    """Kiểm tra và thêm sản phẩm đúng vị trí theo giá và mã."""
    price = check_price(price_text)

    # Chuẩn hóa mã sản phẩm.
    code = code.strip().upper()

    if len(code) != 6 or not code.startswith("NK") or not code[2:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")

    if code in codes:
        raise ValueError(f"Mã sản phẩm đã có: {code}")

    # Loại bỏ khoảng trắng thừa ở hai đầu tên.
    name = name.strip()

    if not 1 <= len(name) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    product = (price, code, name)

    # Tìm vị trí chèn theo cả giá và mã.
    position = bisect_left(catalog, (price, code))

    catalog.insert(position, product)
    codes.add(code)

    return product, position
