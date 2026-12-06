"""Chương trình CLI quầy đổi tiền mới dịp Tết - Vietcombank Hoàn Kiếm."""

from __future__ import annotations

from doi_tien import (
    count_ways_v1,
    count_ways_v2,
    fewest_notes,
    format_benchmark_table,
    format_fewest_notes_message,
    format_vnd,
    validate_amount,
)

MAIN_MENU_TEXT = """===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====
1. Phương án ít tờ nhất
2. Số cách đổi
3. Lịch sử đổi trong phiên
4. Đo so sánh hai giải pháp
5. Thoát"""

SUB_MENU_TEXT = """1. Giải pháp 1  2. Giải pháp 2
Chọn giải pháp: """


def _parse_int_input(raw: str) -> int | None:
    """Chuyển chuỗi nhập thành số nguyên nếu hợp lệ, ngược lại trả về None."""
    cleaned = raw.strip()
    if not cleaned:
        return None
    if cleaned.startswith(("+", "-")):
        sign = cleaned[0]
        digits = cleaned[1:]
        if not digits.isdigit():
            return None
        return int(sign + digits)
    if not cleaned.isdigit():
        return None
    return int(cleaned)


def _prompt_and_validate_amount() -> tuple[bool, int]:
    """Đọc số tiền từ input và kiểm tra hợp lệ; in thông báo lỗi chuẩn nếu sai."""
    raw_amount = input("Số tiền đổi (đồng): ")
    parsed = _parse_int_input(raw_amount)
    ok, valid_amt, err_msg = validate_amount(parsed)
    if not ok or valid_amt is None:
        print(err_msg)
        return False, 0
    return True, valid_amt


def run_cli() -> None:
    """Chạy vòng lặp menu chính của chương trình."""
    session_history: list[str] = []

    while True:
        print(MAIN_MENU_TEXT)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            ok, amount = _prompt_and_validate_amount()
            if ok:
                notes = fewest_notes(amount)
                message = format_fewest_notes_message(notes)
                session_history.append(f"{format_vnd(amount)} -> {message}")
                print(message)
        elif choice == "2":
            sol_choice = input(SUB_MENU_TEXT).strip()
            if sol_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
            else:
                ok, amount = _prompt_and_validate_amount()
                if ok:
                    ways = (
                        count_ways_v1(amount)
                        if sol_choice == "1"
                        else count_ways_v2(amount)
                    )
                    print(f"Có {ways} cách đổi {format_vnd(amount)}.")
        elif choice == "3":
            if not session_history:
                print("Chưa có lượt đổi nào.")
            else:
                for entry in session_history:
                    print(entry)
        elif choice == "4":
            print(format_benchmark_table())
        elif choice == "5":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print("\n[menu chính]")


if __name__ == "__main__":
    run_cli()