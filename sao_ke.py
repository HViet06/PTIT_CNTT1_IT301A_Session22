
"""Sao kê tài khoản BIDV theo ngày."""

from bisect import bisect_left, bisect_right
import random
import timeit


def make_rows():
    """Có sẵn. Dữ liệu mẫu."""
    return [
        ("2026-12-01", "GD0001", 15000000, "Nhận lương"),
        ("2026-12-01", "GD0002", -350000, "Thanh toán điện"),
        ("2026-12-03", "GD0003", -1200000, "Chuyển khoản"),
        ("2026-12-05", "GD0004", -89000, "Mua sắm online"),
        ("2026-12-05", "GD0005", 2000000, "Nhận chuyển khoản"),
        ("2026-12-05", "GD0006", -45000, "Cà phê"),
        ("2026-12-08", "GD0007", -5000000, "Gửi tiết kiệm"),
        ("2026-12-10", "GD0008", -150000, "Nạp điện thoại")
    ]


def money(value):
    """Có sẵn. Định dạng số tiền."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_date(text):
    """Có sẵn. Kiểm tra định dạng ngày."""
    t = text.strip()
    p = t.split("-")

    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    return t


def period_scan(rows, start, end):
    """Có sẵn. Bản cũ duyệt cả sổ."""
    return [r for r in rows if start <= r[0] <= end]


class Statement:
    """Quản lý sổ giao dịch và danh sách ngày song song."""

    def __init__(self, rows=()):
        self.rows = list(rows)
        self.dates = [r[0] for r in self.rows]
        self.next_no = len(self.rows) + 1

    def add(self, date_text, amount_text, note):
        """Thêm giao dịch, cùng ngày thì đứng sau giao dịch cũ."""

        # Kiểm tra ngày.
        date = check_date(date_text)

        # Kiểm tra số tiền.
        amount_text = amount_text.strip()

        try:
            amount = int(amount_text)
        except ValueError:
            raise ValueError(
                "Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000"
            )

        if amount == 0 or not -500000000 <= amount <= 500000000:
            raise ValueError(
                "Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000"
            )

        # Kiểm tra nội dung.
        note = note.strip()

        if not 1 <= len(note) <= 30:
            raise ValueError(
                "Nội dung phải có từ 1 đến 30 ký tự"
            )

        # Tạo mã giao dịch tăng dần.
        code = f"GD{self.next_no:04d}"

        # Tìm vị trí sau tất cả giao dịch cùng ngày.
        position = bisect_right(self.dates, date)

        row = (date, code, amount, note)

        # Chèn vào hai danh sách song song.
        self.rows.insert(position, row)
        self.dates.insert(position, date)

        # Chỉ tăng mã sau khi thêm thành công.
        self.next_no += 1

        return code, position

    def bounds(self, start_text, end_text):
        """Tìm hai mốc của khoảng ngày bằng bisect."""

        start = check_date(start_text)
        end = check_date(end_text)

        if start > end:
            raise ValueError(
                f"Khoảng ngày không hợp lệ: {start} - {end}"
            )

        # Vị trí đầu tiên có ngày >= start.
        left = bisect_left(self.dates, start)

        # Vị trí đầu tiên có ngày > end.
        right = bisect_right(self.dates, end)

        return left, right

    def period(self, start_text, end_text):
        """Trả về danh sách giao dịch trong khoảng ngày."""

        left, right = self.bounds(start_text, end_text)

        return self.rows[left:right]

    def summary(self, start_text, end_text):
        """Tính số giao dịch, tiền vào và tiền ra."""

        rows = self.period(start_text, end_text)

        # Tổng tiền vào là các khoản dương.
        incoming = sum(
            row[2] for row in rows if row[2] > 0
        )

        # Tổng tiền ra giữ nguyên giá trị âm.
        outgoing = sum(
            row[2] for row in rows if row[2] < 0
        )

        return len(rows), incoming, outgoing


def fake_rows(rng, count):
    """Có sẵn. Tạo sổ giả đã xếp theo ngày."""
    days = sorted(
        "2026-%02d-%02d" % (
            rng.randint(1, 12),
            rng.randint(1, 28)
        )
        for _ in range(count)
    )

    return [
        (
            date,
            "GD%06d" % k,
            rng.choice((-1, 1)) * rng.randint(1, 500) * 1000,
            "x"
        )
        for k, date in enumerate(days)
    ]


def benchmark(sizes=(20000, 40000, 80000), queries=200):
    """Đo thời gian duyệt cả sổ và tìm bằng bisect."""

    rng = random.Random(20)

    # Tạo các khoảng ngày dùng chung cho mọi kích thước.
    pairs = []

    for _ in range(queries):
        first = "2026-%02d-%02d" % (
            rng.randint(1, 12),
            rng.randint(1, 28)
        )
        second = "2026-%02d-%02d" % (
            rng.randint(1, 12),
            rng.randint(1, 28)
        )

        pairs.append((min(first, second), max(first, second)))

    results = []

    for size in sizes:
        rows = fake_rows(rng, size)
        statement = Statement(rows)

        # Đo tổng thời gian duyệt cả sổ.
        scan_time = timeit.timeit(
            lambda: [
                period_scan(rows, start, end)
                for start, end in pairs
            ],
            number=1
        ) * 1000

        # Đo tổng thời gian tìm bằng bisect.
        bisect_time = timeit.timeit(
            lambda: [
                statement.period(start, end)
                for start, end in pairs
            ],
            number=1
        ) * 1000

        results.append((size, scan_time, bisect_time))

    return results
