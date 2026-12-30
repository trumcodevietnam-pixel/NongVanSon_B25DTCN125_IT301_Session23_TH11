"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return []

    total = 0
    for i in range(k):
        total += nightly[i]

    totals = [total]
    for i in range(k, n):
        # Cửa sổ mới thêm đêm i và bỏ đêm i-k, không cộng lại toàn bộ cửa sổ.
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)
    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ rẻ nhất; bằng giá lấy ngày sớm nhất."""
    totals = window_totals(nightly, k)
    if len(totals) == 0:
        return None

    cheapest_day = 0
    cheapest_total = totals[0]
    for day in range(1, len(totals)):
        # Chỉ thay ngày tốt nhất khi tổng nhỏ hơn; bằng giá thì giữ ngày sớm hơn.
        if totals[day] < cheapest_total:
            cheapest_day = day
            cheapest_total = totals[day]
    return cheapest_day, cheapest_total


def stays_within(nightly, k, budget):
    """List ngày nhận phòng có tổng giá không vượt ngân sách."""
    totals = window_totals(nightly, k)
    days = []
    for day in range(len(totals)):
        if totals[day] <= budget:
            days.append(day)
    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo; bảng giá không đủ k đêm thì chỉ trả thông báo."""
    totals = window_totals(nightly, k)
    n = len(nightly)
    if len(totals) == 0:
        return [f"{k} đêm: bảng giá chỉ có {n} đêm"]

    cheapest = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)
    lines = [f"{k} đêm rẻ nhất: nhận ngày {cheapest[0]}, tổng {cheapest[1]}"]
    if len(days) == 0:
        lines.append(f"Vừa ngân sách {budget}: nhận ngày không có ngày nào")
    else:
        day_text = ", ".join(str(day) for day in days)
        lines.append(f"Vừa ngân sách {budget}: nhận ngày {day_text}")
    return lines


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
