# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Phân tích Input / Output

Quy ước: `nightly` là list số nguyên hoặc số thực, mỗi phần tử là giá một đêm (nghìn đồng), ngày được đánh số từ 0. `n = len(nightly)`. `k` là số đêm khách muốn ở; `budget` là ngân sách.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trường hợp đặc biệt / bẫy |
|---|---|---|---|
| `window_totals(nightly, k)` | `nightly: list`; `k: int` | List tổng giá của tất cả cửa sổ k đêm, phần tử thứ d ứng với ngày nhận phòng d. Số phần tử là `n-k+1`. | `k <= 0`: ném `ValueError("số đêm phải lớn hơn 0")`. `k > n`, kể cả bảng rỗng: trả `[]`. `k=1`: trả các giá từng đêm; `k=n`: trả list có đúng một tổng. |
| `cheapest_stay(nightly, k)` | `nightly: list`; `k: int` | Tuple `(ngày_nhận_phòng, tổng_giá)` của kỳ nghỉ có tổng nhỏ nhất. | `k <= 0`: cùng `ValueError`. `k > n` hoặc `nightly=[]`: trả `None`. Nếu nhiều cửa sổ bằng giá thấp nhất, chọn ngày nhỏ nhất vì chỉ cập nhật khi gặp tổng **nhỏ hơn**. |
| `stays_within(nightly, k, budget)` | `nightly: list`; `k: int`; `budget: int/float` | List các ngày nhận phòng tăng dần, có tổng `<= budget`. | `k <= 0`: cùng `ValueError`. `k > n` hoặc bảng rỗng: `[]`. Tổng bằng ngân sách vẫn được nhận. |
| `stay_report(nightly, k, budget)` | `nightly: list`; `k: int`; `budget: int/float` | List gồm 2 chuỗi: dòng kỳ nghỉ rẻ nhất và dòng các ngày vừa ngân sách. | `k <= 0`: cùng `ValueError`. Nếu `k > n` hoặc bảng rỗng: chỉ trả một dòng `"{k} đêm: bảng giá chỉ có {n} đêm"`. Nếu không có ngày vừa ngân sách, dòng 2 ghi `nhận ngày không có ngày nào`. |

## 2. Quy trình bốn bước của Lesson 01

1. **Lời giải tính lại từ đầu:** Với mỗi ngày nhận phòng `d`, tính tổng `nightly[d] + ... + nightly[d+k-1]`. Lặp qua tất cả ngày có thể nhận phòng.
2. **Phần việc lặp thừa:** Hai cửa sổ liên tiếp gần như giống nhau. Cửa sổ ngày d gồm `nightly[d]` đến `nightly[d+k-1]`; cửa sổ ngày d+1 gồm `nightly[d+1]` đến `nightly[d+k]`. Có `k-1` đêm dùng chung. Cộng lại k phần tử ở mỗi cửa sổ làm lặp việc tính tổng của k-1 đêm.
3. **Kỹ thuật bỏ phần lặp:** Tính tổng cửa sổ đầu tiên một lần. Khi trượt sang phải, bỏ giá đêm cũ `nightly[i-k]` và thêm giá đêm mới `nightly[i]`: `total = total + nightly[i] - nightly[i-k]`. Mỗi lần trượt chỉ cần một phép cộng và một phép trừ.
4. **Cách đối chiếu:** Dùng cách tính trực tiếp `sum(nightly[d:d+k])` làm kết quả chuẩn trên dữ liệu nhỏ/ngẫu nhiên; so sánh với `window_totals`. Sau đó kiểm tra ngày rẻ nhất, các ngày trong ngân sách, các trường hợp biên và bài kiểm tra dữ liệu lớn.

## 3. Giải thuật `window_totals` từng bước và lưu đồ

- **B1:** Nếu `k <= 0`, phát sinh `ValueError("số đêm phải lớn hơn 0")`.
- **B2:** Gán `n = len(nightly)`. Nếu `k > n`, trả `[]`.
- **B3:** Cộng k giá đầu tiên để có tổng cửa sổ nhận phòng ngày 0.
- **B4:** Đưa tổng đầu tiên vào list `totals`.
- **B5:** Duyệt `i` từ `k` đến `n-1`. Mỗi lần cập nhật tổng bằng tổng cũ cộng giá đêm mới `nightly[i]` rồi trừ giá đêm rời cửa sổ `nightly[i-k]`.
- **B6:** Thêm tổng mới vào `totals`.
- **B7:** Trả `totals`.

Lưu đồ dạng chữ:

```text
Bắt đầu
   |
   v
k <= 0 ? ---- Có ----> ValueError
   |
  Không
   v
k > n ? ------ Có ----> Trả []
   |
  Không
   v
Tính tổng k đêm đầu tiên
   |
   v
Lưu tổng đầu tiên
   |
   v
Còn đêm mới i từ k đến n-1?
   | Có
   v
total = total + nightly[i] - nightly[i-k]
   |
   v
Thêm total vào list
   |
   +------ quay lại kiểm tra i
   |
  Không
   v
Trả list tổng
   |
 Kết thúc
```

## 4. Chạy tay với k = 3

Dữ liệu: `[800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`.

Tổng cửa sổ đầu tiên (ngày 0): `800 + 800 + 950 = 2550`.

| Lần trượt | Đêm thêm | Đêm bớt | Phép cập nhật | Tổng mới | Ngày nhận phòng |
|---:|---:|---:|---|---:|---:|
| 1 | 1200 (ngày 3) | 800 (ngày 0) | 2550 + 1200 - 800 | 2950 | 1 |
| 2 | 1200 (ngày 4) | 800 (ngày 1) | 2950 + 1200 - 800 | 3350 | 2 |
| 3 | 800 (ngày 5) | 950 (ngày 2) | 3350 + 800 - 950 | 3200 | 3 |
| 4 | 750 (ngày 6) | 1200 (ngày 3) | 3200 + 750 - 1200 | 2750 | 4 |
| 5 | 750 (ngày 7) | 1200 (ngày 4) | 2750 + 750 - 1200 | 2300 | 5 |
| 6 | 800 (ngày 8) | 800 (ngày 5) | 2300 + 800 - 800 | 2300 | 6 |
| 7 | 950 (ngày 9) | 750 (ngày 6) | 2300 + 950 - 750 | 2500 | 7 |

Hai cửa sổ ngày 5 và ngày 6 cùng tổng 2300. Vì vậy `cheapest_stay` phải trả `(5, 2300)`, tức chọn ngày sớm hơn.

## 5. Bộ dữ liệu thử và kết quả

| # | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---:|---|---|---|
| 1 | `nightly=NIGHTLY`, `k=3`, `budget=2500` | Tổng cửa sổ: `[2550,2950,3350,3200,2750,2300,2300,2500,3050,3550,3450,2850]`; rẻ nhất `(5,2300)`; ngày vừa ngân sách `[5,6,7]`. | Trùng khớp; báo cáo in đúng 2 dòng theo đề. |
| 2 | `nightly=NIGHTLY`, `k=3`, `budget=2000` | Rẻ nhất `(5,2300)`; không có cửa sổ nào `<=2000`; ngày vừa ngân sách `[]`. | Trùng khớp; dòng ngân sách ghi `nhận ngày không có ngày nào`. |
| 3 | `nightly=NIGHTLY`, `k=14`, `budget=14000` | Chỉ có 1 cửa sổ, tổng `13150`; rẻ nhất `(0,13150)`; ngày vừa ngân sách `[0]`. | Trùng khớp. |
| 4 | `nightly=NIGHTLY`, `k=15`, `budget=9999` | `k>n` (15>14); `window_totals=[]`, `cheapest_stay=None`, `stays_within=[]`; báo cáo một dòng `15 đêm: bảng giá chỉ có 14 đêm`. | Trùng khớp. |
| 5 | `nightly=[500,300,300,500,300,300]`, `k=2` | Tổng `[800,600,800,800,600]`; hai ngày 1 và 4 cùng rẻ nhất, chọn `(1,600)`. | Trùng khớp. |
| 6 | `nightly=[700,700,700]`, `k=1` | Tổng `[700,700,700]`; rẻ nhất `(0,700)`; với budget 700, ngày vừa ngân sách `[0,1,2]`. | Trùng khớp. |
| 7 | `nightly=[]`, `k=1` | Không đủ đêm: `[]`, `None`, `[]`; báo cáo `1 đêm: bảng giá chỉ có 0 đêm`. | Trùng khớp. |
| 8 | `nightly=NIGHTLY`, `k=0` | Phát sinh `ValueError("số đêm phải lớn hơn 0")`. | Trùng khớp. |

Ngoài các trường hợp trên, test ngẫu nhiên tạo 300 bảng giá nhỏ và đối chiếu `window_totals` với cách tính trực tiếp. Test hiệu năng sử dụng 365.000 đêm và `k=90.000`, yêu cầu tìm kỳ nghỉ rẻ nhất trong 2 giây.

## 6. Độ phức tạp và số phép cộng

Gọi `n` là số đêm, `k` là số đêm mỗi kỳ nghỉ, `m=n-k+1` là số cửa sổ khi `k<=n`.

- **Cách tính lại từ đầu:** Mỗi cửa sổ cộng k giá; có m cửa sổ nên cần khoảng `k*m = k(n-k+1)` phép cộng. Độ phức tạp thời gian `O(k(n-k+1))`, xấp xỉ `O(nk)`. Bộ nhớ lưu kết quả `O(n-k+1)`.
- **Cửa sổ trượt:** Cộng k giá để tạo cửa sổ đầu, sau đó mỗi lần trượt chỉ cần một phép cộng giá mới và một phép trừ giá cũ. Thời gian `O(k + m) = O(n)`; bộ nhớ list kết quả `O(m)`.
- **Với n=365.000, k=90.000:** Có `365.000 - 90.000 + 1 = 275.001` cửa sổ. Cách tính lại cần `90.000 * 275.001 = 24.750.090.000` lượt cộng giá. Cửa sổ trượt cần `89.999` phép cộng để tạo tổng đầu tiên và `275.000` phép cộng giá mới khi trượt, tổng cộng `364.999` phép cộng; đồng thời có `275.000` phép trừ giá cũ.

**Lưu ý:** `cheapest_stay` và `stays_within` đều gọi lại `window_totals` để dùng chung thuật toán cửa sổ trượt, không tự cộng lại từng kỳ nghỉ. Khi `nightly` thay đổi sau khi đã tạo danh sách tổng, cần gọi lại hàm để tính kết quả mới.
