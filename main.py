from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    print("\nCGV VINCOM BÀ TRIỆU - PHÒNG 6")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    hall = make_sample_hall()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(render(hall))
            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")
        elif choice == "2":
            try:
                seat = book(hall, input("Ghế (ví dụ C5): "))
                print(f"Đã đặt ghế {seat}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                seat = cancel(hall, input("Ghế (ví dụ C5): "))
                print(f"Đã hủy ghế {seat}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            raw = input("Số người: ").strip()
            if not raw.isdigit() or not (1 <= int(raw) <= 10):
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            else:
                res = find_block(hall, int(raw))
                if res is None:
                    print("Không còn đủ ghế liền nhau")
                else:
                    print(f"Gợi ý: {res[0]} đến {res[1]}")
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
