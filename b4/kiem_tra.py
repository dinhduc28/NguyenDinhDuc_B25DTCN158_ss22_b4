
import unittest
import subprocess
import sys
import time

from cuoc_taxi import (
    LIMITS,
    RATES,
    check_car,
    parse_km,
    tier_of,
    fare,
    many_trips
)


class TestVinasunFare(unittest.TestCase):

    # Mục 1: Kiểm tra dữ liệu và tìm bậc.

    def test_check_car(self):
        self.assertEqual(check_car("4"), "4")
        self.assertEqual(check_car("7"), "7")

        with self.assertRaises(ValueError):
            check_car("5")

        with self.assertRaises(ValueError):
            check_car("8")

    def test_parse_km(self):
        self.assertEqual(parse_km("12.5"), 125)
        self.assertEqual(parse_km("10"), 100)
        self.assertEqual(parse_km("0.1"), 1)
        self.assertEqual(parse_km("999.9"), 9999)

        invalid_values = [
            "0", "1000", "12.55",
            "1,5", "5.", "abc", "-1",
            "0.0", "1000.0"
        ]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_km(value)

    def test_tier_of(self):
        test_cases = [
            (10, 1),
            (11, 2),
            (100, 2),
            (101, 3),
            (300, 3),
            (301, 4)
        ]

        for distance, expected in test_cases:
            with self.subTest(distance=distance):
                self.assertEqual(
                    tier_of(distance),
                    expected - 1
                )

    # Mục 2: Kiểm tra cước lũy tiến.

    def test_fare_4_seats(self):
        self.assertEqual(fare("4", 125), 188200)
        self.assertEqual(fare("4", 100), 154200)
        self.assertEqual(fare("4", 101), 155560)

    def test_fare_7_seats(self):
        self.assertEqual(fare("7", 125), 210000)
        self.assertEqual(fare("7", 100), 171400)

    def test_fare_boundaries(self):
        self.assertEqual(fare("4", 10), 12000)
        self.assertEqual(fare("4", 11), 13580)
        self.assertEqual(fare("4", 300), 426200)
        self.assertEqual(fare("4", 301), 427300)

    # Mục 3: Kiểm tra nhiều chuyến và hiệu năng.

    def test_many_trips(self):
        results = many_trips("4", "12.5; 0.8; 31")

        self.assertEqual(len(results), 3)

        self.assertEqual(
            results[0],
            (125, 2, 188200)
        )

        self.assertEqual(
            results[1],
            (8, 0, 9600)
        )

        self.assertEqual(
            results[2],
            (310, 3, 429200)
        )

    def test_many_trips_invalid(self):
        with self.assertRaises(ValueError) as context:
            many_trips("4", "12.5; 0.8; 12.55; 31")

        self.assertEqual(
            str(context.exception),
            "Chuyến thứ 3: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )

    def test_many_trips_empty(self):
        with self.assertRaises(ValueError) as context:
            many_trips("4", " ; ; ")

        self.assertEqual(
            str(context.exception),
            "Chưa nhập chuyến nào"
        )

    def test_many_trips_invalid_car(self):
        with self.assertRaises(ValueError):
            many_trips("5", "12.5; 10")

    def test_performance(self):
        distances = ";".join(["12.5"] * 100000)

        start = time.perf_counter()

        results = many_trips("4", distances)

        elapsed = time.perf_counter() - start

        self.assertEqual(len(results), 100000)
        self.assertLess(elapsed, 2.0)

    # Mục 4: Chạy main.py và kiểm tra đầu ra.

    def test_main_output(self):
        user_input = "\n".join([
            "1",
            "3", "12.5",
            "3", "10",
            "3", "10.1",
            "3", "0",
            "3", "12.55",
            "3", "1,5",
            "2", "7",
            "1",
            "3", "12.5",
            "2", "5",
            "4", "12.5; 0.8; 31",
            "4", "12.5; 0; 31",
            "4", " ; ; ",
            "9",
            "5"
        ]) + "\n"

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        expected_messages = [
            "Bậc 1 (đến 1.0 km): 12.000đ/km",
            "Bậc 2 (đến 10.0 km): 15.800đ/km",
            "12.5 km | bậc 3 | 188.200đ",
            "10.0 km | bậc 2 | 154.200đ",
            "10.1 km | bậc 3 | 155.560đ",
            "Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân",
            "Đang tính cho xe 7 chỗ",
            "12.5 km | bậc 3 | 210.000đ",
            "Lỗi: Loại xe phải là 4 hoặc 7",
            "Tổng 3 chuyến: 627.000đ",
            "Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân",
            "Lỗi: Chưa nhập chuyến nào"
        ]

        for message in expected_messages:
            with self.subTest(message=message):
                self.assertIn(message, output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
