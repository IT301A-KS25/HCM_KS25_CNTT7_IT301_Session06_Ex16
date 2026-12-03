# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm                              | Đầu vào (kiểu dữ liệu)| Trả về khi hợp lệ    | Trả về trong các bẫy |
|----------------------------------|-----------------------|----------------------|---|
| `rotate_v1(drivers, k)`          | drivers: list, k: int |List mới sau khi xoay | List rỗng trả [] |
| `rotate_v2(drivers, k)`          | drivers: list, k: int |List mới sau khi xoay | List rỗng trả [] |
| `next_round_message(drivers, k)` | drivers: list, k: int |Chuỗi thông báo       | List rỗng trả thông báo không có tài xế |

## 2. Giải pháp 1

Ý tưởng: Dùng pop(0) và append()
Tạo một list mới để không làm thay đổi list gốc.
Dùng pop(0) lấy tài xế đầu tiên.
Dùng append() đưa tài xế đó xuống cuối.
Lặp lại k lần
Để xử lý k lớn hoặc âm, dùng:
k = k % len(drivers)

Minh họa trên ví dụ ở mục 1:
["An", "Bình", "Chi", "Dũng", "Em"]

Lượt	pop(0)	append()	            Hàng sau lượt
Ban đầu			                        An, Bình, Chi, Dũng, Em
1	    An	    Đưa An xuống cuối	    Bình, Chi, Dũng, Em, An
2	    Bình	Đưa Bình xuống cuối	    Chi, Dũng, Em, An, Bình

kq: ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:
Bước 1: Tạo list mới từ drivers
Bước 2: Nếu list rỗng thì trả về list rỗng
Bước 3: Tính k = k % số lượng tài xế
Bước 4: Lặp k lần:
    Lấy tài xế đầu tiên bằng pop(0)
    Đưa tài xế vừa lấy xuống cuối bằng append()
Bước 5: Trả về list mới

## 3. Giải pháp 2

Ý tưởng: Dùng cắt list 
Thay vì xoay từng lượt, ta xác định vị trí bắt đầu sau khi xoay rồi chia danh sách thành hai phần

Minh họa trên ví dụ ở mục 1:
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
k = 2

Chia thành hai phần:
drivers[k:]  # ["Chi", "Dũng", "Em"]
drivers[:k]  # ["An", "Bình"]

Sau đó nối hai phần lại:
result = drivers[k:] + drivers[:k]

kq: ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:
Bước 1: Nếu list rỗng thì trả về list rỗng
Bước 2: Tính k = k % số lượng tài xế
Bước 3: Lấy phần từ vị trí k đến cuối
Bước 4: Lấy phần từ đầu đến vị trí k
Bước 5: Nối hai phần lại
Bước 6: Trả về list mới

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây)  | Giải pháp 2 (giây)     | Số thao tác GP1 | Số thao tác GP2 |
|------------|---------------------|------------------------|-----------------|---|
| 10 000     | 0.30141340001136996 | 0.00010920000204350799 | 99980001        | 20000 |
| 20 000     | 1.6042870999954175  | 0.0008259000023826957  | 399960001       | 40000 |
| 40 000     | 3.6313820000068517  | 0.0005476000078488141  | 1599920001      | 80000 |

Python: 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)]
Máy: Windows-11-10.0.22631-SP0

## 5. So sánh

| Tiêu chí             | Giải pháp 1              | Giải pháp 2 |
|----------------------|--------------------------|---|
| Thời gian (Big-O)    | O(n²)                    | O(n) |
| Bộ nhớ phụ (Big-O)   | O(n)                     | O(n) |
| Kết quả đo           | Chậm hơn                 | Nhanh hơn |
| Dễ đọc, dễ bảo trì   | Dễ hiểu, giống nghiệp vụ | Ngắn gọn, dễ hiểu |
| Phù hợp với bối cảnh | Hàng ít tài xế           | Hàng nhiều tài xế |

Giải pháp được chọn và lý do:
Chọn giải pháp 2 sử dụng slicing vì:
Thời gian thực hiện nhanh hơn giải pháp 1
Phù hợp với hệ thống có thể có 100.000 tài xế
Đáp ứng yêu cầu xử lý dữ liệu lớn trong 1 giây
Không làm thay đổi danh sách gốc                                                                                                    
Code ngắn gọn, dễ đọc và dễ bảo trì

## 6. Chạy tay
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
k = 2

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
|Ban đầu        | An, Bình, Chi, Dũng, Em                       | An, Bình, Chi, Dũng, Em |
|Bước 1         | pop(0) lấy An, append() đưa An xuống cuối     | drivers[2:] → Chi, Dũng, Em |
|Kết quả bước 1 | Bình, Chi, Dũng, Em, An                       | Chi, Dũng, Em |
|Bước 2         | pop(0) lấy Bình, append() đưa Bình xuống cuối | drivers[:2] → An, Bình |
|Kết quả cuối   | Chi, Dũng, Em, An, Bình                       | Chi, Dũng, Em, An, Bình |

Số tham chiếu phải dịch: 
Giải pháp 1: 2 × (5 - 1) = 8 tham chiếu (mỗi lần pop(0) phải dịch chuyển 4 phần tử).
Giải pháp 2: 0 tham chiếu phải dịch chuyển (dùng slicing và nối list, không dịch chuyển phần tử tại chỗ).
