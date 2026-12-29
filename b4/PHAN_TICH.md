
# PHÂN TÍCH - VINASUN FARE CLI

## 1. Phân tích bài toán

Taxi Vinasun tính cước theo phương pháp lũy tiến.

Quãng đường được lưu theo đơn vị 0,1 km để tránh sai số số thực.

Ví dụ:

12.5 km được lưu thành 125.

Các ngưỡng bậc:

LIMITS = [10, 100, 300]

Bảng giá xe 4 chỗ:

[12000, 15800, 13600, 11000]

Bảng giá xe 7 chỗ:

[13000, 17600, 15000, 12400]

Mỗi phần quãng đường thuộc một bậc sẽ được tính theo đơn giá của bậc đó.

## 2. Input và Output của từng chức năng

### Chức năng 1: Xem bảng cước

Input:
- Không có dữ liệu nhập.

Output:
- Hiển thị bảng giá của loại xe đang chọn.
- Có 4 bậc cước.

Ví dụ xe 4 chỗ:

Bậc 1 (đến 1.0 km): 12.000đ/km
Bậc 2 (đến 10.0 km): 15.800đ/km
Bậc 3 (đến 30.0 km): 13.600đ/km
Bậc 4 (trên 30.0 km): 11.000đ/km

### Chức năng 2: Chọn loại xe

Input:
- Nhập 4 hoặc 7.

Output:

Đang tính cho xe 7 chỗ

Nếu nhập loại xe không hợp lệ:

Lỗi: Loại xe phải là 4 hoặc 7

Chương trình mặc định bắt đầu bằng xe 4 chỗ.

### Chức năng 3: Tính cước một chuyến

Input:
- Quãng đường từ 0.1 đến 999.9 km.
- Tối đa một chữ số thập phân.

Output:
- Quãng đường.
- Bậc cước.
- Tổng tiền.

Ví dụ:

12.5 km | bậc 3 | 188.200đ

Các trường hợp sai:

- 0: không hợp lệ.
- 1000: vượt giới hạn.
- 12.55: có quá một chữ số thập phân.
- 1,5: sai định dạng.
- 5.: sai định dạng.
- Chữ: sai định dạng.

Thông báo:

Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân

### Chức năng 4: Tính cước nhiều chuyến

Input:

12.5; 0.8; 31

Output:
- Hiển thị kết quả từng chuyến.
- Hiển thị tổng tiền của tất cả chuyến.

Nếu có một chuyến sai:
- Không hiển thị kết quả các chuyến trước.
- Không hiển thị tổng tiền.
- Chỉ thông báo lỗi của chuyến sai đầu tiên.

Ví dụ:

Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân

Nếu không nhập chuyến nào:

Lỗi: Chưa nhập chuyến nào

### Chức năng 5: Thoát

Input:
- Người dùng nhập 5.

Output:

Tạm biệt!

## 3. Tìm bậc bằng bisect

### 3.1. Hai hàm bisect

Có hai cách tìm kiếm:

- bisect_left: tìm vị trí đầu tiên có giá trị lớn hơn hoặc bằng giá trị cần tìm.
- bisect_right: tìm vị trí đầu tiên có giá trị lớn hơn giá trị cần tìm.

Bài toán quy định ngưỡng thuộc bậc dưới.

Ví dụ:
- Đến 1 km thuộc bậc 1.
- Đến 10 km thuộc bậc 2.
- Đến 30 km thuộc bậc 3.

Vì vậy cần dùng bisect_right.

Code:

```python
from bisect import bisect_right

LIMITS = [10, 100, 300]

def tier_of(tenths):
    return bisect_right(LIMITS, tenths)
```

Hàm trả về chỉ số từ 0 đến 3, khi hiển thị cộng thêm 1.

### 3.2. Bảng so sánh hai hàm

| Quãng đường | Giá trị | bisect_left | bisect_right |
|---|---:|---:|---:|
| 1 km | 10 | 0 | 1 |
| 1.1 km | 11 | 1 | 1 |
| 10 km | 100 | 1 | 2 |
| 10.1 km | 101 | 2 | 2 |
| 30 km | 300 | 2 | 3 |
| 30.1 km | 301 | 3 | 3 |

Bảng bậc đúng:

| Quãng đường | Bậc |
|---|---:|
| 1 km | 1 |
| 1.1 km | 2 |
| 10 km | 2 |
| 10.1 km | 3 |
| 30 km | 3 |
| 30.1 km | 4 |

Kết luận:

Dùng bisect_right vì giá trị đúng ngưỡng phải thuộc bậc dưới.

## 4. Thuật toán tính cước lũy tiến

### 4.1. Ý tưởng

Không lấy toàn bộ quãng đường nhân với đơn giá của bậc cuối.

Phải chia quãng đường thành từng phần theo các ngưỡng:

- Bậc 1: từ 0 đến 1 km.
- Bậc 2: trên 1 đến 10 km.
- Bậc 3: trên 10 đến 30 km.
- Bậc 4: trên 30 km.

Công thức:

Tiền mỗi bậc = Số km thuộc bậc × Đơn giá bậc đó.

Tổng cước bằng tổng tiền của 4 bậc.

Vì lưu bằng đơn vị 0,1 km nên:

Tiền mỗi bậc = Số đơn vị 0,1 km × Đơn giá / 10.

### 4.2. Chạy tay chuyến 12.5 km

Quãng đường:

12.5 km = 125 đơn vị.

Xe 4 chỗ có bảng giá:

[12000, 15800, 13600, 11000]

Tính từng bậc:

Bậc 1:

10 đơn vị = 1 km.

10 × 12000 / 10 = 12.000đ.

Bậc 2:

100 - 10 = 90 đơn vị = 9 km.

90 × 15800 / 10 = 142.200đ.

Bậc 3:

125 - 100 = 25 đơn vị = 2.5 km.

25 × 13600 / 10 = 34.000đ.

Bậc 4:

Không có quãng đường.

Tổng:

12.000 + 142.200 + 34.000 = 188.200đ.

Kết quả:

12.5 km | bậc 3 | 188.200đ

### 4.3. Vì sao lưu theo 0,1 km?

Nếu sử dụng số thực, các phép tính có thể xuất hiện sai số do cách máy tính biểu diễn số thập phân.

Ví dụ:

0.1 + 0.2 có thể không bằng chính xác 0.3.

Do đó, lưu quãng đường theo đơn vị 0,1 km bằng số nguyên giúp:

- So sánh ngưỡng chính xác.
- Không gặp sai số số thực khi tìm bậc.
- Tính cước bằng phép toán số nguyên.
- Dễ kiểm tra dữ liệu hợp lệ.

## 5. Thêm bậc cước mới

Nếu sử dụng chuỗi if...elif:

- Phải sửa điều kiện.
- Phải sửa phần tính tiền.
- Phải sửa nhiều vị trí trong chương trình.
- Dễ nhầm dấu < và <=.

Nếu sử dụng bisect:

Chỉ cần cập nhật:

1. LIMITS: thêm ngưỡng mới.
2. RATES: thêm đơn giá tương ứng cho xe 4 chỗ và 7 chỗ.

Không cần sửa hàm tier_of vì hàm tự tìm vị trí theo danh sách ngưỡng.

Lưu ý: Hàm fare cũng cần bảo đảm xử lý đủ số bậc mới khi thay đổi số bậc trong thiết kế.

### Độ phức tạp

Gọi n là số ngưỡng.

- bisect_left: O(log n).
- bisect_right: O(log n).
- Tra bậc bằng tier_of: O(log n).

Với bài này chỉ có 3 ngưỡng nên thời gian tra bậc gần như không đổi.

## 6. Xử lý nhiều chuyến

Hàm many_trips thực hiện:

Bước 1: Nhận chuỗi các chuyến.

Bước 2: Tách chuỗi bằng dấu chấm phẩy.

Bước 3: Bỏ các phần tử rỗng.

Bước 4: Nếu không còn chuyến nào thì báo lỗi.

Bước 5: Duyệt từng chuyến và kiểm tra quãng đường.

Bước 6: Nếu có chuyến sai thì dừng và báo đúng số thứ tự chuyến.

Bước 7: Nếu tất cả đều hợp lệ thì trả về danh sách kết quả.

Bước 8: Chương trình menu in từng chuyến và tổng tiền.

Cách làm này bảo đảm một chuyến sai thì không in kết quả dở dang.

## 7. Luồng chương trình

1. Bắt đầu chương trình.
2. Chọn mặc định xe 4 chỗ.
3. Hiển thị menu chính.
4. Nhập chức năng.
5. Nếu chọn 1: xem bảng cước.
6. Nếu chọn 2: chọn xe 4 hoặc 7.
7. Nếu chọn 3: nhập quãng đường và tính một chuyến.
8. Nếu chọn 4: nhập danh sách và tính nhiều chuyến.
9. Nếu chọn 5: thoát chương trình.
10. Nếu nhập sai: thông báo lỗi và quay lại menu.

Sơ đồ:

```text
          Bắt đầu
              |
       Chọn xe 4 chỗ
              |
          Hiện menu
              |
       Nhập lựa chọn
              |
      +-------+-------+
      |       |       |
      1       2       3
      |       |       |
     Xem    Chọn xe  Tính một
    bảng              chuyến
     giá                |
      |                 |
      +--------+--------+
               |
               4
               |
          Tính nhiều
            chuyến
               |
          Quay lại menu
               |
               5
               |
           Kết thúc
```

## 8. Kết luận

Bài sử dụng bisect_right để tìm bậc cước chính xác tại các ngưỡng.

Cước được tính lũy tiến theo từng phần quãng đường.

Các ưu điểm:

- Không cần chuỗi if...elif để tìm bậc.
- Xử lý chính xác các giá trị đúng ngưỡng.
- Hạn chế sai số khi tính tiền.
- Dễ cập nhật bảng cước.
- Hỗ trợ hai loại xe.
- Kiểm tra dữ liệu đầu vào.
- Xử lý được 100.000 chuyến với thuật toán tra bậc O(log n).
