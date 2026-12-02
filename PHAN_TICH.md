# Phân tích và thiết kế: số cách ghép thẻ quà tặng

## 1. Input / Output

| Hàm | Đầu vào | Trả về |
|---|---|---|
| `clean_values(values)` | List mệnh giá | List số nguyên dương, không trùng, tăng dần. Rỗng nếu không có mệnh giá hợp lệ. |
| `count_pay_ways_v1(amount, values)` | `amount`: int, `values`: list | Số cách ghép. `amount=0` → 1, `amount<0` → 0. Bỏ mệnh giá 0, âm, trùng. |
| `count_pay_ways_v2(amount, values)` | `amount`: int, `values`: list | Số cách ghép. `amount=0` → 1, `amount<0` → 0. Bỏ mệnh giá 0, âm, trùng. |
| `pay_ways_message(amount, values)` | `amount`: int, `values`: list | Chuỗi thông báo. `amount<=0` → `Số tiền không hợp lệ.` |

## 2. Giải pháp 1

Ý tưởng: Đệ quy theo từng mệnh giá. Với mỗi mệnh giá, có 2 nhánh: dùng thêm một thẻ cùng mệnh giá hoặc bỏ sang mệnh giá tiếp theo. Vì luôn xử lý mệnh giá theo thứ tự nên không đếm khác thứ tự thành cách mới.

Ví dụ 100 với 10, 20, 50: hàm lần lượt xét các nhánh dùng 10 tiếp, bỏ 10; sau đó xét 20 và 50. Nhánh đạt phần dư 0 được tính 1 cách.

Mã giả:

```text
count(index, remaining):
    nếu remaining = 0: trả 1
    nếu remaining < 0 hoặc index hết: trả 0
    dùng mệnh giá index:
        count(index, remaining - value[index])
    bỏ mệnh giá index:
        count(index + 1, remaining)
    trả tổng hai nhánh
```

Đệ quy: có 2 nhánh ở mỗi lời gọi. Base case: còn 0 tiền → 1; âm tiền hoặc hết mệnh giá → 0. Tiến gần base case bằng cách giảm `remaining` hoặc tăng `index`. Độ sâu call stack lớn nhất xấp xỉ `amount + số mệnh giá`, nên amount 1.000 có thể vượt giới hạn đệ quy.

## 3. Giải pháp 2

Ý tưởng: Dùng bảng động `ways[0..amount]`. `ways[s]` là số cách tạo ra tổng `s` bằng các mệnh giá đã xét. Với mỗi mệnh giá, cập nhật từ nhỏ đến lớn để một mệnh giá có thể dùng nhiều lần.

Ví dụ với 10, 20: bắt đầu `ways[0]=1`. Sau khi xét 10, các ô 10, 20, 30, 40 được tăng dần. Sau khi xét 20, `ways[40]` nhận thêm cách tạo 20 trước rồi cộng thêm 20.

Mã giả:

```text
ways[0] = 1
các ô còn lại = 0

với mỗi value:
    với total từ value đến amount:
        ways[total] += ways[total - value]

trả ways[amount]
```

Không dùng đệ quy. Bộ nhớ chính là bảng `amount + 1`.

## 4. Đo thời gian và số lời gọi

Đo bằng `timeit`, thẻ 1, 2, 5, 10, 20, 50.

| Số tiền | GP1 (giây) | GP2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---:|---:|---:|---:|---:|
| 50 | 0.002638 | 0.000008 | 38.853 | 0 |
| 100 | 0.038845 | 0.000019 | 545.667 | 0 |
| 150 | 0.288524 | 0.000032 | 3.085.369 | 0 |
| 200 | 1.134853 | 0.000047 | 11.411.833 | 0 |

Python: 3.13.5  
Máy đo: Linux x86_64, môi trường chạy bài hiện tại.

GP2 đo 1 lần tương ứng khoảng 1.000 lượt chạy để giảm nhiễu; GP1 chạy 1 lần do số lời gọi lớn.

Kiểm tra thêm: GP2 với amount 1.000 trả `103119386`, thời gian đo khoảng 0.000330 giây.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | Xấp xỉ hàm mũ theo amount, rất chậm khi amount lớn | O(k × amount), k là số mệnh giá |
| Bộ nhớ phụ, kể cả call stack | O(amount + k) stack trong trường hợp sâu nhất | O(amount) |
| Kết quả đo | 200 mất khoảng 1.13 giây, tăng rất nhanh | 200 mất khoảng 0.000047 giây |
| Dễ đọc, dễ bảo trì | Dễ hiểu ý tưởng đệ quy nhưng nhiều nhánh | Ngắn, rõ, dễ kiểm soát |
| Phù hợp bối cảnh | Không phù hợp amount 1.000 | Phù hợp, không phụ thuộc độ sâu đệ quy |

Chọn giải pháp 2 cho `pay_ways_message`.

Lý do: amount tối đa 1.000 và yêu cầu dưới 2 giây. GP2 chạy nhanh hơn rất nhiều, không có RecursionError, bộ nhớ O(amount). GP1 đã mất khoảng 1.13 giây ở amount 200 và số lời gọi tăng lên hơn 11 triệu.

## 6. Chạy tay

### Giải pháp 1: 40 nghìn, thẻ 10, 20

Gọi `F(i, s)`, với `i` là mệnh giá đang xét và `s` là số tiền còn lại.

Một phần cây lời gọi:

```text
F(10,40)
├─ F(10,30)
│  ├─ F(10,20)
│  │  ├─ F(10,10)
│  │  │  ├─ F(10,0) = 1
│  │  │  └─ F(20,10) = 0
│  │  └─ F(20,20)
│  │     ├─ F(20,0) = 1
│  │     └─ F(hết,20) = 0
│  └─ F(20,30)
│     ├─ F(20,10) = 0
│     └─ F(hết,30) = 0
└─ F(20,40)
   ├─ F(20,20)
   │  ├─ F(20,0) = 1
   │  └─ F(hết,20) = 0
   └─ F(hết,40) = 0
```

Các cách hợp lệ: 10+10+10+10 và 20+20, nên kết quả 2.

Bài toán con bị tính lặp lại: `F(20,20)` và `F(20,10)` xuất hiện ở nhiều nhánh.

### Giải pháp 2: 40 nghìn, thẻ 10, 20

Bảng bắt đầu:

```text
ways[0..40] = [1, 0, 0, ..., 0]
```

Sau thẻ 10:

```text
ways[0] = 1
ways[10] = 1
ways[20] = 1
ways[30] = 1
ways[40] = 1
```

Sau thẻ 20:

```text
ways[0] = 1
ways[10] = 1
ways[20] = 2
ways[30] = 2
ways[40] = 3
```

Ba cách ở 40:

```text
10+10+10+10
10+10+20
20+20
```

Không có bài toán con bị tính lại theo cây đệ quy. Mỗi ô được cập nhật lại có chủ đích khi thêm một mệnh giá.
