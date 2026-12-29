
"""Tính cước taxi Vinasun theo bậc quãng đường."""

from bisect import bisect_right
import re

LIMITS = [10, 100, 300]

RATES = {
    "4": [12000, 15800, 13600, 11000],
    "7": [13000, 17600, 15000, 12400]
}

NAMES = {
    "4": "xe 4 chỗ",
    "7": "xe 7 chỗ"
}


def money(value):
    """Có sẵn. Định dạng số tiền."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. Hiển thị quãng đường."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Kiểm tra và trả về loại xe hợp lệ."""
    car = str(text).strip()

    if car not in ("4", "7"):
        raise ValueError("Loại xe phải là 4 hoặc 7")

    return car


def parse_km(text):
    """Chuyển quãng đường sang đơn vị 0,1 km."""
    error = (
        "Quãng đường phải từ 0.1 đến 999.9 km, "
        "tối đa một chữ số thập phân"
    )

    text = str(text).strip()

    # Kiểm tra định dạng số, không chấp nhận dấu phẩy.
    if re.fullmatch(r"\d+(?:\.\d)?", text) is None:
        raise ValueError(error)

    parts = text.split(".")

    if len(parts) == 1:
        tenths = int(parts[0]) * 10
    else:
        tenths = int(parts[0]) * 10 + int(parts[1])

    # Kiểm tra giới hạn quãng đường.
    if not 1 <= tenths <= 9999:
        raise ValueError(error)

    return tenths


def tier_of(tenths):
    """Tìm bậc bằng bisect_right, không dùng if hoặc vòng lặp."""
    return bisect_right(LIMITS, tenths)


def fare(car, tenths):
    """Tính cước lũy tiến theo từng bậc."""
    rates = RATES[car]

    total = 0
    lower = 0

    # Tính phần quãng đường thuộc từng bậc.
    for index, upper in enumerate(LIMITS + [tenths]):
        distance = max(0, min(tenths, upper) - lower)

        total += distance * rates[index] // 10

        lower = upper

        if lower >= tenths:
            break

    return total


def many_trips(car, text):
    """Tính cước nhiều chuyến, sai một chuyến thì báo lỗi."""
    car = check_car(car)

    # Loại bỏ các phần rỗng.
    trips = [
        item.strip()
        for item in text.split(";")
        if item.strip()
    ]

    if not trips:
        raise ValueError("Chưa nhập chuyến nào")

    results = []

    # Kiểm tra và tính toàn bộ chuyến trước khi trả kết quả.
    for index, trip in enumerate(trips, start=1):
        try:
            tenths = parse_km(trip)
        except ValueError as error:
            raise ValueError(
                f"Chuyến thứ {index}: {error}"
            )

        tier = tier_of(tenths)
        total = fare(car, tenths)

        results.append((tenths, tier, total))

    return results
