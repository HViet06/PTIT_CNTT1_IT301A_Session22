
"""Chương trình menu dòng lệnh sao kê BIDV."""

from sao_ke import Statement, make_rows, money, benchmark


def show_menu():
    """In menu chính."""
    print()
    print("===== BIDV - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê")
    print("2. Thêm giao dịch")
    print("3. Tra giao dịch theo khoảng ngày")
    print("4. Đo so sánh hai cách tra")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách giao dịch."""
    for date, code, amount, note in rows:
        print(f"{date} | {code} | {money(amount)} | {note}")


def main():
    """Vòng lặp menu chính."""

    statement = Statement(make_rows())

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_rows(statement.rows)

            elif choice == "2":
                date = input("Ngày (YYYY-MM-DD): ")
                amount = input("Số tiền (âm là tiền ra): ")
                note = input("Nội dung: ")

                code, position = statement.add(date, amount, note)

                print(f"Đã thêm {code} ở vị trí {position}")

            elif choice == "3":
                start = input("Từ ngày (YYYY-MM-DD): ")
                end = input("Đến ngày (YYYY-MM-DD): ")

                rows = statement.period(start, end)

                show_rows(rows)

                count, incoming, outgoing = statement.summary(
                    start, end
                )

                print(
                    f"Có {count} giao dịch | "
                    f"tiền vào {money(incoming)} | "
                    f"tiền ra {money(outgoing)}"
                )

            elif choice == "4":
                print("n | duyệt cả sổ (ms) | bisect (ms)")

                results = benchmark()

                for size, scan_time, bisect_time in results:
                    print(
                        f"{size} | {scan_time:.2f} | {bisect_time:.2f}"
                    )

            elif choice == "5":
                print(
                    f"Sổ có {len(statement.rows)} giao dịch. Tạm biệt!"
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
