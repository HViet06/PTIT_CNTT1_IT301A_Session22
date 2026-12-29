
"""Chương trình menu lọc sản phẩm theo giá Nguyễn Kim."""

from loc_gia import (
    make_catalog,
    money,
    check_price,
    in_range,
    below,
    at_least,
    suggest,
    add_product
)


def show_menu():
    """In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách sản phẩm và tổng số sản phẩm."""
    for index, (price, code, name) in enumerate(rows, 1):
        print(f"{index}. {code} | {name} | {money(price)}")

    print(f"Có {len(rows)} sản phẩm")


def filter_menu(catalog):
    """Menu phụ lọc sản phẩm theo giá."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")

    choice = input("Chọn cách lọc (1-4): ").strip()

    try:
        if choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            rows = in_range(catalog, low, high)
            show_rows(rows)

        elif choice == "2":
            price = check_price(input("Giá: "))
            rows = below(catalog, price)
            show_rows(rows)

        elif choice == "3":
            price = check_price(input("Giá: "))
            rows = at_least(catalog, price)
            show_rows(rows)

        elif choice == "4":
            return

        else:
            raise ValueError("Lựa chọn lọc phải từ 1 đến 4")

    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp xử lý menu chính."""
    catalog = make_catalog()
    codes = {product[1] for product in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_rows(catalog)

            elif choice == "2":
                filter_menu(catalog)

            elif choice == "3":
                budget = check_price(input("Nhập ngân sách: "))
                best, next_product = suggest(catalog, budget)

                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(
                        f"Vừa túi tiền nhất: {best[1]} | "
                        f"{best[2]} | {money(best[0])}"
                    )

                if next_product is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(
                        f"Rẻ nhất vượt ngân sách: {next_product[1]} | "
                        f"{next_product[2]} | {money(next_product[0])}"
                    )

            elif choice == "4":
                price_text = input("Giá sản phẩm: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")

                product, position = add_product(
                    catalog, codes, price_text, code, name
                )

                print(
                    f"Đã thêm {product[1]} ở vị trí {position + 1}"
                )

            elif choice == "5":
                print(
                    f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!"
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
