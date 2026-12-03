
import timeit
import platform
import sys

from xoay_vong import rotate_v1, rotate_v2

print("Python:", sys.version)
print("Máy:", platform.platform())

for n in [10000, 20000, 40000]:
    drivers = list(range(n))
    k = n - 1

    time_v1 = timeit.timeit(
        lambda: rotate_v1(drivers, k),
        number=1
    )

    time_v2 = timeit.timeit(
        lambda: rotate_v2(drivers, k),
        number=1
    )

    print("n =", n)
    print("Giải pháp 1:", time_v1)
    print("Giải pháp 2:", time_v2)
    print("Số thao tác GP1:", k * (n - 1))
    print("Số tham chiếu GP2:", 2 * n)
    print("----------------------")
