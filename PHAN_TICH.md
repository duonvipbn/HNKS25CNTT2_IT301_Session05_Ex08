# Bài 8 — GrabFood Combo Advisor CLI

## Input, output và trường hợp biên

| Chức năng | Input | Output / trường hợp biên |
|---|---|---|
| Xem thực đơn | Không có | In mã, tên và giá của từng món. |
| Gợi ý combo | Ngân sách nguyên từ 10.000 đến 2.000.000 | Chọn tổng giá lớn nhất không quá ngân sách; hòa thì chọn ít món, rồi thứ tự món sớm nhất. Không có món vừa ngân sách thì in `Không có món nào vừa ngân sách.` |
| Đếm combo | Chọn một trong hai giải pháp và ngân sách | Đếm các tập món không rỗng có tổng giá không vượt ngân sách. Ngân sách nhỏ hơn giá món rẻ nhất cho kết quả 0; ngân sách 5.000đ chỉ có combo Trà đá, không tính tập rỗng. |
| Đo | Thực đơn giả lập 16, 18, 20 món; ngân sách 150.000đ | In thời gian từng giải pháp. |
| Menu / nhập sai / thoát | Lựa chọn menu, giải pháp, ngân sách | Ngân sách không phải số nguyên hoặc ngoài khoảng hợp lệ in `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000`; menu phụ sai in `Lựa chọn không hợp lệ.`; menu chính sai in thông báo yêu cầu số 1–5. Lựa chọn 5 in `Chúc ngon miệng!`. |

## Luồng chương trình và gợi ý combo

Menu khởi tạo bản sao thực đơn mẫu → nhận lựa chọn → kiểm tra ngân sách bằng `parse_budget` → gọi hàm nghiệp vụ tương ứng. `best_combo` duyệt đệ quy hai nhánh lấy/bỏ món tại mỗi vị trí. Nhánh lấy món chỉ được mở khi giá món không vượt phần ngân sách còn lại. Sau mỗi bước, so sánh hai ứng viên theo tổng giá, số món và danh sách chỉ số món; thực đơn gốc không bị thay đổi.

## Hai giải pháp đếm

### Giải pháp 1: cây chọn / bỏ món

Ở mỗi món, đệ quy tạo nhánh bỏ món và nhánh lấy món. Khi tổng đã vượt ngân sách, trả 0 ngay: tất cả giá đều dương nên các món sau không thể làm tổng giảm. Khi đã xét hết món, đếm 1 nếu tổng dương, nếu không trả 0 để loại tập rỗng.

Ví dụ 3 món A, B, C:

```text
count(A, B, C)
├─ bỏ A: count(B, C)
│  ├─ bỏ B: count(C)
│  └─ lấy B: count(C, tổng + B)
└─ lấy A: count(B, C, tổng + A)
   ├─ bỏ B: count(C, tổng + A)
   └─ lấy B: count(C, tổng + A + B)
```

Với n món, về cơ bản xét **2ⁿ tập con** (một số nhánh dừng sớm khi vượt ngân sách). Đây là cách đơn giản nhưng thời gian tăng theo hàm mũ.

### Giải pháp 2: quy hoạch động đệ quy có memoization

Trạng thái là `(i, remaining)`: số cách chọn từ món i trở đi với ngân sách còn lại. Cơ sở `i == n` trả 1 vì mọi tiền tố vừa đủ ngân sách là một cách; trừ 1 ở kết quả cuối để bỏ tập rỗng. Nếu giá món hiện tại lớn hơn ngân sách còn lại, bỏ nhánh lấy món; nếu không, tổng số cách là số cách bỏ món cộng số cách lấy món. Lưu kết quả trạng thái vào dictionary để không tính lặp.

Giải pháp này vẫn đệ quy nhưng chỉ tính mỗi trạng thái một lần. Độ phức tạp giả đa thức là O(nB) trạng thái tối đa với giá/ngân sách nguyên và B là ngân sách; bộ nhớ memo O(nB), stack O(n). Khi ngân sách nhỏ so với tổng giá trị các tập con, nhiều nhánh lấy bị bỏ qua. Vì thế cách này đáp ứng 40 món, ngân sách 200.000đ trong dưới một giây; list giá được đọc nhưng không sửa.

## Đo đạc và so sánh

Đo bằng `timeit`, một lần chạy mỗi kích thước trên máy hiện tại, Python 3.14 (ms):

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 16 | 0.140 | 0.100 |
| 18 | 0.196 | 0.138 |
| 20 | 0.279 | 0.157 |

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Cách làm | Đệ quy chọn/bỏ, cắt nhánh khi tổng vượt ngân sách | Đệ quy trạng thái có memoization |
| Kết quả | Đếm mọi tập con hợp lệ, loại tập rỗng | Cùng kết quả; loại tập rỗng sau khi đếm |
| Thời gian | Trường hợp xấu O(2ⁿ); dễ tăng nhanh khi n lớn | Tối đa O(nB) trạng thái với ngân sách nguyên |
| Bộ nhớ phụ | O(n) stack | O(nB) memo và O(n) stack |
| Phù hợp | Thực đơn nhỏ, minh họa vét cạn đơn giản | Thực đơn lớn hơn khi ngân sách giới hạn số trạng thái khả thi |

Ở cỡ 16–20 trên máy này, cả hai đều nhanh; memoization có lợi thế nhỏ. Chọn giải pháp 2 cho dữ liệu thực tế vì vượt qua bài kiểm tra 40 món / 200.000đ; giải pháp 1 vẫn hữu ích để đối chiếu ý tưởng và kết quả ở đầu vào nhỏ.
