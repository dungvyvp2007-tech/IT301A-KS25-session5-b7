"""Module nghiệp vụ đổi tiền mới dịp Tết - Vietcombank Hoàn Kiếm."""

from __future__ import annotations

import timeit

DENOMINATIONS: tuple[int, ...] = (500_000, 200_000, 100_000, 50_000, 20_000, 10_000)
MIN_AMOUNT = 10_000
MAX_AMOUNT = 3_000_000
STEP_AMOUNT = 10_000

ERR_INVALID_AMOUNT = (
    "Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ"
)


# --- Nhóm hàm tiện ích định dạng & kiểm tra dữ liệu ---


def format_vnd(amount: int) -> str:
    """Định dạng số nguyên thành chuỗi tiền tệ Việt Nam, ví dụ 500000 -> '500.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def validate_amount(amount: object) -> tuple[bool, int | None, str | None]:
    """Kiểm tra số tiền hợp lệ: số nguyên, bội của 10.000đ, từ 10.000đ đến 3.000.000đ."""
    if isinstance(amount, bool) or not isinstance(amount, int):
        return False, None, ERR_INVALID_AMOUNT
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT or amount % STEP_AMOUNT != 0:
        return False, None, ERR_INVALID_AMOUNT
    return True, amount, None


# --- Chức năng 1: Phương án ít tờ nhất (đệ quy trên mệnh giá, không vòng lặp) ---


def fewest_notes(
    amount: int,
    index: int = 0,
    denoms: tuple[int, ...] = DENOMINATIONS,
) -> list[tuple[int, int]]:
    """Tìm phương án ít tờ nhất bằng đệ quy trên các mệnh giá (không dùng vòng lặp).

    Trả về danh sách các cặp (mệnh_giá, số_tờ) với số_tờ > 0.
    """
    if index >= len(denoms) or amount <= 0:
        return []

    denom = denoms[index]
    count = amount // denom
    remainder = amount - count * denom
    rest = fewest_notes(remainder, index + 1, denoms)

    if count > 0:
        return [(denom, count), *rest]
    return rest


def format_fewest_notes_message(notes: list[tuple[int, int]]) -> str:
    """Định dạng danh sách (mệnh_giá, số_tờ) thành chuỗi 'Đổi: <k> tờ <mệnh giá>, ...'."""
    parts = [f"{count} tờ {format_vnd(denom)}" for denom, count in notes if count > 0]
    return "Đổi: " + ", ".join(parts)


# --- Chức năng 2: Số cách đổi (2 giải pháp khác nhau, cùng kết quả) ---


def count_ways_v1(
    amount: int,
    index: int = 0,
    denoms: tuple[int, ...] = DENOMINATIONS,
) -> int:
    """Giải pháp 1: Đệ quy thuần túy (hoặc dùng thêm 1 tờ mệnh giá hiện tại, hoặc bỏ mệnh giá)."""
    if amount == 0:
        return 1
    if amount < 0 or index >= len(denoms):
        return 0
    take_one = count_ways_v1(amount - denoms[index], index, denoms)
    skip_denom = count_ways_v1(amount, index + 1, denoms)
    return take_one + skip_denom


def count_ways_v2(
    amount: int,
    denoms: tuple[int, ...] = DENOMINATIONS,
) -> int:
    """Giải pháp 2: Quy hoạch động quy ước theo đơn vị 10.000đ (nhanh, không đệ quy sâu)."""
    if amount < 0 or amount % STEP_AMOUNT != 0:
        return 0
    if amount == 0:
        return 1

    target_units = amount // STEP_AMOUNT
    denom_units = [d // STEP_AMOUNT for d in denoms if d % STEP_AMOUNT == 0]

    # dp[u] lưu số cách đổi thành u * 10.000đ
    dp = [0] * (target_units + 1)
    dp[0] = 1

    for unit in denom_units:
        for state in range(unit, target_units + 1):
            dp[state] += dp[state - unit]

    return dp[target_units]


# --- Chức năng 4: Đo so sánh hai giải pháp ---


def measure_solutions(
    amounts: tuple[int, ...] = (500_000, 1_000_000, 1_500_000),
    repeat: int = 5,
) -> list[tuple[int, float, float]]:
    """Đo thời gian thực thi (ms) của count_ways_v1 và count_ways_v2 bằng timeit."""
    results: list[tuple[int, float, float]] = []
    for amt in amounts:
        v1_sec = timeit.timeit(lambda a=amt: count_ways_v1(a), number=repeat) / repeat
        v2_sec = timeit.timeit(lambda a=amt: count_ways_v2(a), number=repeat) / repeat
        results.append((amt, v1_sec * 1000.0, v2_sec * 1000.0))
    return results


def format_benchmark_table(
    amounts: tuple[int, ...] = (500_000, 1_000_000, 1_500_000),
    repeat: int = 5,
) -> str:
    """Trả về bảng chuỗi so sánh thời gian chạy giữa giải pháp 1 và giải pháp 2."""
    rows = measure_solutions(amounts, repeat=repeat)
    lines = ["số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)"]
    for amt, ms1, ms2 in rows:
        lines.append(f"{format_vnd(amt)} | {ms1:.2f} | {ms2:.2f}")
    return "\n".join(lines)