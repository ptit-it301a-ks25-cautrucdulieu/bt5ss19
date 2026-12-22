# Phân tích – Bài 5: Lỗi thứ tự gọi khách lên xe FUTA

## 1. Input / Output

- `app`: list các tuple `(giờ_đặt: str, mã_vé: str)`, đã tăng dần theo giờ.
- `counter`: cùng cấu trúc, cũng đã tăng dần; một trong hai hoặc cả hai có thể rỗng.
- `boarding_order(app, counter)` trả về list mã vé theo giờ tăng dần; nếu trùng giờ thì app trước. Hai list đầu vào được giữ nguyên.

Trường hợp thường: sáu vé mẫu trả `['V512', 'V108', 'V430', 'V220', 'V601', 'V305']`. Nếu một nguồn rỗng, kết quả là các vé của nguồn còn lại. Nếu cả hai rỗng, trả `[]`. Nếu cùng giờ ở đầu, vé app được chọn trước. Khi một nguồn hết, toàn bộ phần còn lại của nguồn kia vẫn được nối vào kết quả.

## 2. Chạy tay mã lỗi cũ

Ký hiệu mỗi trạng thái là các phần tử còn lại trước vòng lặp; `result` là kết quả đã lấy.

| Vòng | app còn lại | counter còn lại | So sánh tuple | Lấy | result sau vòng |
|---|---|---|---|---|---|
| 1 | V512, V430, V601 | V108, V220, V305 | (07:05,V512) <= (07:05,V108) là False vì so tiếp mã vé | V108 | V108 |
| 2 | V512, V430, V601 | V220, V305 | (07:05,V512) <= (07:40,V220) là True | V512 | V108,V512 |
| 3 | V430, V601 | V220, V305 | 07:20 <= 07:40 | V430 | V108,V512,V430 |
| 4 | V601 | V220, V305 | 08:00 <= 07:40 là False | V220 | V108,V512,V430,V220 |
| 5 | V601 | V305 | 08:00 <= 09:10 | V601 | V108,V512,V430,V220,V601 |

Sau vòng 5, `app=[]`, `counter=[('09:10','V305')]`. Vòng `for` đầu duyệt `app` nên không thêm gì; vòng `for` thứ hai cũng duyệt nhầm `app`, nên vẫn không thêm V305. Nếu counter hết trước, vòng `for` đầu sẽ thêm phần app còn lại; vòng `for` thứ hai lại thêm chính phần app đó lần nữa. Vì vậy lỗi thiếu vé ở quầy không lộ ra trong trường hợp quầy hết trước, nhưng khi ấy lại có nguy cơ thêm trùng vé app.

`pop(0)` làm dịch chuyển các phần tử phía sau một vị trí. Với list dài n, một lần có thể cần O(n) bước; lặp nhiều lần có thể dẫn đến O(n²). Ngoài ra `pop(0)` làm thay đổi list đầu vào.

## 3. Các lỗi và bước trộn

- So tuple đầy đủ ở điều kiện `app[0] <= counter[0]` làm sai quy tắc cùng giờ (B2: chọn phần tử nhỏ hơn theo khóa giờ, không được dùng mã vé làm khóa phụ). Chỉ so `app[i][0] <= counter[j][0]`; dấu `<=` bảo đảm app trước khi bằng giờ.
- Hai vòng `for` cuối cùng đều duyệt `app`; vòng thứ hai phải duyệt `counter` (B5: nối phần còn lại của cả hai nguồn).
- `pop(0)` vừa phá dữ liệu đầu vào, vừa tốn thời gian; dùng hai chỉ số i, j (B1: khởi tạo; B2: so/chọn; B3: tăng chỉ số bên được lấy; B4: lặp đến khi một bên hết; B5: chép phần còn lại).

## 4. Giải thuật đúng

1. Tạo `result=[]`, đặt `i=j=0`.
2. Khi cả hai chỉ số còn trong phạm vi, so giờ `app[i][0]` và `counter[j][0]`.
3. Nếu giờ app nhỏ hơn hoặc bằng, thêm mã app và tăng i; ngược lại thêm mã quầy và tăng j.
4. Chép phần app còn lại, sau đó chép phần counter còn lại.
5. Trả list mới.

Lưu đồ:

```mermaid
flowchart TD
    A[Khởi tạo result, i=0, j=0] --> B{i < len(app) và j < len(counter)?}
    B -- Có --> C{app[i].time <= counter[j].time?}
    C -- Có --> D[Thêm mã app; i tăng]
    C -- Không --> E[Thêm mã quầy; j tăng]
    D --> B
    E --> B
    B -- Không --> F[Chép phần app còn lại]
    F --> G[Chép phần counter còn lại]
    G --> H[Trả result]
```

## 5. Đếm phép so sánh và độ phức tạp

Ở dữ liệu mẫu, các phép so sánh giờ là: 07:05 với 07:05; 07:05 với 07:40; 07:20 với 07:40; 08:00 với 07:40; 08:00 với 09:10. Tổng cộng **5 phép so sánh giờ**. Tổng quát, nhiều nhất n+m-1 phép so sánh khi cả hai nguồn đều có phần tử; thời gian O(n+m), bộ nhớ phụ O(n+m) cho kết quả.

Nếu quy định cùng giờ ưu tiên quầy, chỉ cần đổi đúng một ký tự trong điều kiện: `<=` thành `<`.

## 6. Bộ dữ liệu kiểm thử

| Trường hợp | app | counter | Kết quả mong đợi |
|---|---|---|---|
| Mẫu | A1@07:05,A2@07:20 | C1@07:05,C2@07:40 | A1,C1,A2,C2 |
| Một nguồn rỗng | [] | C1@07:00 | C1 |
| Cùng giờ đầu hai list | A1@08:00 | C1@08:00 | A1,C1 |
| Quầy còn nhiều khi app hết | A1@07:00 | C1@07:01,C2@07:02,C3@07:03 | A1,C1,C2,C3 |
| App còn nhiều khi quầy hết | A1@07:00,A2@07:02,A3@07:03 | C1@07:01 | A1,C1,A2,A3 |
| Cả hai rỗng | [] | [] | [] |

Kết quả chạy thật: `pytest -q` – **6 passed**. Kịch bản chạy thử trong `len_xe.py` in đúng 6 mã vé, số khách 6 và số vé mỗi nguồn 3; hai list vẫn nguyên vẹn.
