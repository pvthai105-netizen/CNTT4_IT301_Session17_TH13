"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals."""
    n = len(arrivals)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arrivals[i] > arrivals[j]:
                count += 1
    return count


def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng dùng Merge Sort đệ quy; không sửa arrivals."""
    def merge_sort(arr):
        n = len(arr)
        if n <= 1:
            return arr, 0
        mid = n // 2 
        left, left_count = merge_sort(arr[:mid])
        right, right_count = merge_sort(arr[mid:])
        result = []
        count = left_count + right_count
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                count += len(left) - i
                j += 1
        result += left[i:] + right[j:]
        return result, count
    _, total = merge_sort(arrivals.copy())
    return total



def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn."""
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"
    overtakes = count_overtakes_v2(arrivals)
    if overtakes == 0:
        return "Không có cặp chuyến nào vượt nhau"
    total_pairs = n * (n - 1) // 2
    return f"Số cặp chuyến vượt nhau: {overtakes} trên {total_pairs} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
