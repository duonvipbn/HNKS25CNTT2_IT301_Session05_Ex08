"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for item in menu:
                print(f"{item[0]} | {item[1]} | {money(item[2])}")
        elif choice == "2":
            try:
                budget = parse_budget(input("Ngân sách (đồng): "))
                chosen = best_combo(menu, budget)
                if not chosen:
                    print("Không có món nào vừa ngân sách.")
                else:
                    total = sum(item[2] for item in chosen)
                    names = ", ".join(item[1] for item in chosen)
                    print(f"Combo {money(total)} ({len(chosen)} món): {names}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            solution = input("1. Giải pháp 1  2. Giải pháp 2\nChọn giải pháp: ").strip()
            if solution not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            try:
                budget = parse_budget(input("Ngân sách (đồng): "))
                prices = [item[2] for item in menu]
                counter = count_combos_v1 if solution == "1" else count_combos_v2
                print(f"Có {counter(prices, budget)} combo trong {money(budget)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, first_ms, second_ms in benchmark(SIZES):
                print(f"{size} | {first_ms:.2f} | {second_ms:.2f}")
        elif choice == "5":
            print("Chúc ngon miệng!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
