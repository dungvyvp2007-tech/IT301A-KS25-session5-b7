"""Bộ kiểm thử tự động 7 mục cho Vietcombank Tet Exchange CLI."""

from __future__ import annotations

import ast
import inspect
import subprocess
import sys
import time

import doi_tien as dt


def _has_loop(func: object) -> bool:
    """Kiểm tra AST của hàm có chứa vòng lặp for/while hay không."""
    source = inspect.getsource(func)  # type: ignore[arg-type]
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While)):
            return True
    return False


def _calls_self(func: object, func_name: str) -> bool:
    """Kiểm tra AST của hàm có gọi đệ quy chính nó hay không."""
    source = inspect.getsource(func)  # type: ignore[arg-type]
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == func_name:
                return True
    return False


def test_1_fewest_notes_no_loop_and_formatting() -> None:
    """Mục 1: fewest_notes đệ quy không vòng lặp và định dạng đúng."""
    assert not _has_loop(dt.fewest_notes)
    notes = dt.fewest_notes(1_780_000)
    assert notes == [(500_000, 3), (200_000, 1), (50_000, 1), (20_000, 1), (10_000, 1)]
    msg = dt.format_fewest_notes_message(notes)
    assert msg == "Đổi: 3 tờ 500.000đ, 1 tờ 200.000đ, 1 tờ 50.000đ, 1 tờ 20.000đ, 1 tờ 10.000đ"


def test_2_base_cases_10k_and_20k() -> None:
    """Mục 2: Trường hợp cơ sở 10.000đ có 1 cách; 20.000đ có 2 cách."""
    assert dt.count_ways_v1(10_000) == 1
    assert dt.count_ways_v2(10_000) == 1
    assert dt.count_ways_v1(20_000) == 2
    assert dt.count_ways_v2(20_000) == 2


def test_3_two_solutions_agree_and_distinct_methods() -> None:
    """Mục 3: Hai giải pháp khác cách làm, cho cùng kết quả trên các mốc."""
    assert _calls_self(dt.count_ways_v1, "count_ways_v1")
    assert not _calls_self(dt.count_ways_v2, "count_ways_v2")
    for amt in (30_000, 100_000, 500_000, 1_000_000):
        assert dt.count_ways_v1(amt) == dt.count_ways_v2(amt)


def test_4_invalid_amounts() -> None:
    """Mục 4: Số tiền không phải bội 10.000, ngoài phạm vi hoặc không phải số nguyên bị từ chối."""
    for bad in (5_000, 15_000, 3_010_000, -10_000, 0, "100000", 12.5):
        ok, _, err = dt.validate_amount(bad)
        assert not ok
        assert err == dt.ERR_INVALID_AMOUNT


def test_5_large_amount_3m_under_1s() -> None:
    """Mục 5: 3.000.000đ có 393.119 cách và count_ways_v2 chạy dưới 1 giây."""
    start = time.perf_counter()
    ways = dt.count_ways_v2(3_000_000)
    elapsed = time.perf_counter() - start
    assert ways == 393_119
    assert elapsed < 1.0, f"Chạy quá lâu: {elapsed:.3f}s"


def test_6_benchmark_output() -> None:
    """Mục 6: Bảng đo chức năng 4 chứa các mốc 500.000đ, 1.000.000đ, 1.500.000đ."""
    table = dt.format_benchmark_table((500_000, 1_000_000, 1_500_000), repeat=2)
    assert "số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)" in table
    assert "500.000đ |" in table
    assert "1.000.000đ |" in table
    assert "1.500.000đ |" in table


def test_7_cli_end_to_end() -> None:
    """Mục 7: Tự chạy main.py với nhiều lựa chọn và dữ liệu sai, kiểm tra thông báo."""
    inputs = "\n".join(
        [
            "3",          # lịch sử rỗng
            "9",          # menu chính sai
            "1",          # ít tờ nhất hợp lệ
            "1780000",
            "1",          # ít tờ nhất với số tiền sai
            "25000",
            "3",          # lịch sử có 1 mục
            "2",          # menu phụ sai
            "7",
            "2",          # giải pháp 1 với 500.000đ
            "1",
            "500000",
            "2",          # giải pháp 2 với 3.000.000đ
            "2",
            "3000000",
            "4",          # đo so sánh
            "5",          # thoát
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=20,
        check=False,
    )
    assert proc.returncode == 0, f"main.py lỗi: {proc.stderr}"
    out = proc.stdout
    assert "Chưa có lượt đổi nào." in out
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in out
    assert "Đổi: 3 tờ 500.000đ, 1 tờ 200.000đ, 1 tờ 50.000đ, 1 tờ 20.000đ, 1 tờ 10.000đ" in out
    assert "Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ" in out
    assert "Lựa chọn không hợp lệ." in out
    assert "Có 451 cách đổi 500.000đ." in out
    assert "Có 393119 cách đổi 3.000.000đ." in out


def main() -> None:
    tests = [
        test_1_fewest_notes_no_loop_and_formatting,
        test_2_base_cases_10k_and_20k,
        test_3_two_solutions_agree_and_distinct_methods,
        test_4_invalid_amounts,
        test_5_large_amount_3m_under_1s,
        test_6_benchmark_output,
        test_7_cli_end_to_end,
    ]
    for idx, fn in enumerate(tests, start=1):
        fn()
        print(f"[PASS] Mục {idx}: {fn.__name__}")
    print("Đạt cả 7 mục kiểm tra!")


if __name__ == "__main__":
    main()