# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `arrivals`: `list[str]` (giờ `HH:MM` theo thứ tự xuất bến) | `int`: số cặp `(i < j)` có `arrivals[i] > arrivals[j]` | Mảng rỗng / 1 phần tử → `0`; bằng nhau (`==`) không tính |
| `count_overtakes_v2` | `arrivals`: `list[str]` (không sửa list gốc) | `int`: giống `v1` | Mảng rỗng / 1 phần tử → `0`; bằng nhau (`==`) không tính |
| `overtake_report` | `arrivals`: `list[str]` | `str`: `"Số cặp chuyến vượt nhau: <k> trên <n*(n-1)//2> cặp"` | `[]` → `"Không có chuyến"`; `k == 0` (gồm mảng 1 phần tử) → `"Không có cặp chuyến nào vượt nhau"` |

## 2. Giải pháp 1: Vét cạn (Brute Force)

- **Ý tưởng:** Duyệt mọi cặp chỉ số `(i, j)` với `0 <= i < j < n`; nếu chuyến xuất bến trước đến muộn hơn (`arrivals[i] > arrivals[j]`) thì tăng bộ đếm.
- **Minh họa:** Với `["12:05", "11:55", "12:05"]`, xét 3 cặp: `(12:05, 11:55)` tính `+1`; `(12:05, 12:05)` và `(11:55, 12:05)` không tính → kết quả `1`.
- **Giải thuật từng bước:**
  1. Gán `n = len(arrivals)`, `count = 0`.
  2. Lặp `i` từ `0` đến `n - 1`:
     - Lặp `j` từ `i + 1` đến `n - 1`:
       - Nếu `arrivals[i] > arrivals[j]`: `count += 1`.
  3. Trả về `count`.

## 3. Giải pháp 2: Chia để trị (Merge Sort)

- **Ý tưởng:** Đếm nghịch thế kết hợp sắp xếp trộn trên bản sao `arr = list(arrivals)`. Khi trộn hai nửa đã sắp xếp `[left..mid)` và `[mid..right)`, nếu `arr[i] > arr[j]` thì `arr[j]` nhỏ hơn **toàn bộ** `mid - i` phần tử còn lại bên nửa trái.
- **Minh họa:** Trộn `L = ["11:40", "11:55", "12:05"]` và `R = ["11:50", "12:05", "12:30"]`: khi gặp `11:55 > 11:50` thì cộng ngay `2` cặp (`(11:55, 11:50)` và `(12:05, 11:50)`). Dùng `<=` khi so sánh để bỏ qua giờ bằng nhau.
- **Giải thuật từng bước:**
  1. Nếu `n <= 1`, trả về `0`. Tạo bản sao `arr = list(arrivals)` và mảng phụ `temp`.
  2. Đệ quy chia đôi `[left..right)` tại `mid = (left + right) // 2`, tính tổng cặp vượt nhau ở nửa trái và nửa phải.
  3. Trộn hai nửa bằng hai con trỏ `i = left`, `j = mid`:
     - Nếu `arr[i] <= arr[j]`: ghi `arr[i]` vào `temp`, `i += 1`.
     - Ngược lại: ghi `arr[j]` vào `temp`, cộng `mid - i` vào kết quả, `j += 1`.
  4. Chép phần còn lại vào `temp`, cập nhật `arr[left:right] = temp[left:right]` và trả về tổng số cặp.

## 4. Số phép so sánh và số đo

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.672 | 36,26 | 2,47 |
| 2.000 | 1.999.000 | 19.405 | 134,35 | 4,72 |
| 4.000 | 7.998.000 | 42.816 | 450,92 | 8,06 |

Phiên bản Python, máy đo: `Python 3.14.5`, Windows 11, CPU AMD64 (dữ liệu giờ ngẫu nhiên `random.Random(42)`).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Brute Force) | Giải pháp 2 (Merge Sort) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n \log n)$ |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(n)$ |
| Kết quả đo | Chậm nhanh khi `n` tăng gấp đôi (thời gian ~4×) | Nhanh hơn **~56×** ở `n = 4.000` (`8,06 ms` so với `450,92 ms`) |
| Dễ đọc, dễ bảo trì | Rất ngắn, dễ hiểu | Dài hơn do chia để trị và trộn |
| Phù hợp bối cảnh | Chỉ hợp dữ liệu nhỏ (`n` vài trăm) | Hợp dữ liệu lớn (như `n = 20.000` trong < 2 giây) |

## 6. Lựa chọn và lý do

Chọn **Giải pháp 2 (`count_overtakes_v2`)** cho `overtake_report` vì độ phức tạp $O(n \log n)$ cho tốc độ vượt trội khi dữ liệu lớn (đạt yêu cầu `20.000` chuyến trong dưới `2` giây), giữ nguyên dữ liệu gốc và vẫn dùng bộ nhớ phụ $O(n)$ hoàn toàn chấp nhận được.

## 7. Chạy tay ví dụ sáu chuyến

Dữ liệu: `arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]` (`n = 6`, tổng `15` cặp).

- **Chia đôi:** `L = ["11:40", "12:05", "11:55"]`, `R = ["12:30", "12:05", "11:50"]`.
- **Xử lý nửa trái `L`:**
  - `["12:05"]` trộn `["11:55"]`: `12:05 > 11:55` → **+1** → `["11:55", "12:05"]`.
  - `["11:40"]` trộn `["11:55", "12:05"]`: `11:40 <= 11:55` → **+0** → `["11:40", "11:55", "12:05"]` *(tổng trái = 1)*.
- **Xử lý nửa phải `R`:**
  - `["12:05"]` trộn `["11:50"]`: `12:05 > 11:50` → **+1** → `["11:50", "12:05"]`.
  - `["12:30"]` trộn `["11:50", "12:05"]`: `12:30 > 11:50` (**+1**), `12:30 > 12:05` (**+1**) → `["11:50", "12:05", "12:30"]` *(tổng phải = 3)*.
- **Trộn cuối `["11:40", "11:55", "12:05"]` và `["11:50", "12:05", "12:30"]`:**
  - `11:40 <= 11:50` → lấy `11:40` (**+0**).
  - `11:55 > 11:50` → lấy `11:50` (**+2**: cặp với `11:55`, `12:05`).
  - `11:55 <= 12:05` → lấy `11:55` (**+0**).
  - `12:05 <= 12:05` → lấy `12:05` (**+0**, bằng nhau không tính).
  - Chép nốt `12:05`, `12:30` *(tổng trộn cuối = 2)*.

**Kết quả:** `1 + 3 + 2 = 6` → `"Số cặp chuyến vượt nhau: 6 trên 15 cặp"`.
