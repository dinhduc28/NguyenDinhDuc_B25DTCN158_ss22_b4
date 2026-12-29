
"""Chương trình menu tính cước taxi Vinasun."""

from cuoc_taxi import (
    LIMITS,
    RATES,
    NAMES,
    money,
    show_km,
    check_car,
    parse_km,
    tier_of,
    fare,
    many_trips
)


def show_menu(car):
    """Có sẵn. Hiển thị menu chính."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. Hiển thị bảng giá."""
    lows = [0] + LIMITS

    for k, rate in enumerate(RATES[car]):
        to = (
            "đến " + show_km(LIMITS[k])
            if k < len(LIMITS)
            else "trên " + show_km(lows[k])
        )

        print(
            "Bậc %d (%s): %s/km"
            % (k + 1, to, money(rate))
        )


def main():
    """Vòng lặp menu chính."""
    car = "4"

    while True:
        show_menu(car)

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem bảng cước.
        if choice == "1":
            show_table(car)

        # Chức năng 2: Chọn loại xe.
        elif choice == "2":
            selected_car = input("Chọn loại xe (4/7): ")

            try:
                car = check_car(selected_car)
                print(f"Đang tính cho xe {car} chỗ")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Tính cước một chuyến.
        elif choice == "3":
            distance = input("Quãng đường (km): ")

            try:
                tenths = parse_km(distance)

                tier = tier_of(tenths)
                total = fare(car, tenths)

                print(
                    f"{tenths / 10:.1f} km | "
                    f"bậc {tier + 1} | {money(total)}"
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Tính cước nhiều chuyến.
        elif choice == "4":
            distances = input(
                "Quãng đường các chuyến (km, ngăn cách bằng ;): "
            )

            try:
                results = many_trips(car, distances)

                # Chỉ in sau khi tất cả chuyến đều hợp lệ.
                total = 0

                for tenths, tier, amount in results:
                    print(
                        f"{tenths / 10:.1f} km | "
                        f"bậc {tier + 1} | {money(amount)}"
                    )

                    total += amount

                print(
                    f"Tổng {len(results)} chuyến: {money(total)}"
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 5: Thoát.
        elif choice == "5":
            print("Tạm biệt!")
            break

        # Nhập menu không hợp lệ.
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
