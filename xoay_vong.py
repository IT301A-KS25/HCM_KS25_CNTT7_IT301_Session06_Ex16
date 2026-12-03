"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    result = drivers[:]

    if len(result) == 0:
        return []

    k = k % len(result)

    for i in range(k):
        driver = result.pop(0)
        result.append(driver)
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    if len(drivers) == 0:
        return []

    k = k % len(drivers)

    result = drivers[k:] + drivers[:k]

    return result


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    if len(drivers) == 0:
        return "Chưa có tài xế nào trong hàng."

    result = rotate_v2(drivers, k)

    first = result[0]
    next_drivers = result[1:3]

    return f"Sau {k} lượt, tài xế ưu tiên: {first}, tiếp theo: {', '.join(next_drivers)}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
