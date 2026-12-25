"""Chương trình menu dòng lệnh sổ tour Vietravel. Chạy: python main.py"""
from so_tour import TourBook, make_rows, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETRAVEL - LỊCH KHỞI HÀNH TOUR =====")
    print("1. Xem lịch tour")
    print("2. Thêm tour")
    print("3. Đặt chỗ")
    print("4. Tìm tour gần nhất còn đủ chỗ")
    print("5. Đếm tour trong khoảng ngày")
    print("6. Đo bản cũ và bản mới")
    print("7. Thoát")


def main():
    """Vòng lặp menu dùng TourBook; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = TourBook(make_rows())

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ").strip()
        match choice:
            case "1":
                rows = book.listing()
                for i in range(len(rows)):
                    d, c, s = rows[i]
                    print(f"{d} | {c} | còn {s} chỗ")
            case "2":
                d = input("Ngày khởi hành (YYYY-MM-DD): ")
                c = input("Mã tour: ")
                s = input("Số chỗ: ")
                try:
                    added = book.add(d, c, s)
                    print("Đã thêm " + added)
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                c = input("Mã tour: ")
                s = input("Số chỗ cần đặt: ")
                try:
                    left = book.book(c, s)
                    print(f"Đặt xong, tour còn {left} chỗ")
                except ValueError as e:
                    print("Lỗi:", e)
            case "4":
                d = input("Từ ngày: ")
                s = input("Số chỗ cần: ")
                try:
                    res = book.next_tour(d, s)
                    if res is None:
                        print("Không có tour phù hợp")
                    else:
                        print(f"Tour gần nhất: {res[1]} ngày {res[0]} (còn {res[2]} chỗ)")
                except ValueError as e:
                    print("Lỗi:", e)
            case "5":
                a = input("Từ ngày: ")
                b = input("Đến ngày: ")
                try:
                    cnt = book.count_between(a, b)
                    print(f"Có {cnt} tour")
                except ValueError as e:
                    print("Lỗi:", e)
            case "6":
                rows = benchmark()
                print("n | bản cũ (ms) | bản mới (ms)")
                for i in range(len(rows)):
                    r = rows[i]
                    print(r[0], "|", r[1], "|", r[2])
            case "7":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()
