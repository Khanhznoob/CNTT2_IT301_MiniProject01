# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Quý Khánh
- **Lớp:** D25TXCN08-B (MSV: B25DTCN184)
- **Link repository:** https://github.com/<username>/D25TXCN08-B_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Python 3.10.16

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hàng đợi danh sách liên kết đơn (`LinkedQueue` có `head`, `tail`) | `enqueue` $O(1)$, `dequeue` $O(1)$ | Thao tác vào cuối – ra đầu đều đạt $O(1)$ thực sự nhờ con trỏ `head` và `tail`, không tốn chi phí dịch chuyển phần tử. | `list` của Python vì `pop(0)` mất $O(n)$ do phải dời toàn bộ phần tử phía sau sang trái. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` riêng biệt (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | `goi_xe` $O(1)$ | Tách riêng hai hàng giữ nguyên thứ tự FIFO nội bộ từng nhóm và điều phối tỉ lệ 3:1 trong thời gian hằng số $O(1)$. | Một hàng đợi duy nhất hoặc hàng đợi ưu tiên (Heap) vì phải quét/sắp xếp lại mất $O(n)$ hoặc $O(\log n)$ và khó kiểm soát xen kẽ 3:1. |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt tuần tự bằng con trỏ `prev` và `curr` | `roi_hang` $O(n)$ | Cho phép tháo node bất kỳ (đầu, giữa, cuối) tại chỗ bằng cách nối lại liên kết `prev.next = curr.next` mà không tạo cấu trúc phụ. | Chuyển sang `list` để xoá rồi dựng lại hàng đợi vì tốn thêm $O(n)$ bộ nhớ phụ và nhân đôi số lần duyệt. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | Hai ngăn xếp liên kết (`LinkedStack`: `_lich_su`, `_lam_lai`) kết hợp `list` `ds_lich` | `push`, `pop`, `clear` $O(1)$; `hoan_tac` $O(1)$ (đặt) / $O(n)$ (huỷ) | Cơ chế LIFO của ngăn xếp khớp tự nhiên với nguyên lý hoàn tác/làm lại thao tác gần nhất; `clear()` xoá lịch sử làm lại chỉ mất $O(1)$. | Lưu bản sao toàn bộ `ds_lich` sau mỗi thao tác vì tốn bộ nhớ $O(k \cdot n)$ thay vì chỉ lưu bộ dữ liệu thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$ | Tự động đẩy phần tử cũ nhất ra khi vượt quá 5 xe mà không cần kiểm tra độ dài hay cắt mảng thủ công. | `list` thông thường vì phải gọi `pop(0)` thủ công mỗi khi vượt 5 phần tử. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `BANG_GIA` | $O(k)$ với $k$ là số bậc giá ($k = 3 \Rightarrow O(1)$) | Chia bài toán thành phần kWh thuộc bậc hiện tại và gọi đệ quy cho phần kWh dư trên các bậc còn lại, đúng với mọi số lượng bậc. | Vòng lặp `for`/`while` do vi phạm ràng buộc không dùng vòng lặp của đặc tả FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Chỉ tạo một `Node` mới và gắn trực tiếp vào sau con trỏ `tail` hiện tại. |
| LinkedQueue.dequeue | $O(1)$ | Chỉ lấy giá trị tại `head` và dịch `head` sang `head.next` mà không duyệt danh sách. |
| LinkedQueue.roi_hang | $O(n)$ | Trường hợp xấu nhất xe cần rời nằm ở cuối hàng hoặc không tồn tại nên phải duyệt qua toàn bộ $n$ node. |
| LichSac.huy_lich | $O(n)$ | Phải tìm vị trí biển số trong `ds_lich` và gọi `pop(vi_tri)` khiến các phần tử phía sau bị dịch chuyển. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Phải chèn lại biển số vào đúng chỉ số cũ bằng `ds_lich.insert(vi_tri, bien_so)`, làm dịch chuyển tối đa $n$ phần tử. |
| TramSac.xe_den | $O(n)$ | Phải chuyển hai hàng đợi sang danh sách (`to_list()`) để kiểm tra biển số đã tồn tại trong hàng chờ hay chưa. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra kích thước, gọi một lần `dequeue()` trên một trong hai hàng đợi và thêm vào `deque` có độ dài tối đa 5. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 53.0 | 17.2 | 1.6
40000 | 158.5 | 22.7 | 2.4
80000 | 599.1 | 47.3 | 5.0
```

Nhận xét: Khi $n$ tăng gấp đôi (từ $20.000 \to 40.000 \to 80.000$), thời gian của `list.pop(0)` tăng khoảng **4 lần** (tỉ lệ bậc hai $O(n^2)$ cho $n$ lần lấy phần tử đầu vì mỗi lần `pop(0)` phải dời $O(n)$ phần tử trong mảng động). Ngược lại, `LinkedQueue.dequeue()` và `collections.deque.popleft()` chỉ tăng khoảng **2 lần** (tỉ lệ tuyến tính $O(n)$ cho $n$ thao tác, tức $O(1)$ mỗi lần gọi), trong đó `deque` nhanh hơn `LinkedQueue` nhiều lần do được cài đặt bằng mã C tối ưu theo khối bộ nhớ (block-linked). Kết luận: Trong ứng dụng thực tế nên ưu tiên dùng `collections.deque` của thư viện chuẩn để đạt hiệu năng cao nhất, còn `LinkedQueue` là lựa chọn phù hợp để hiểu rõ cơ chế con trỏ $O(1)$ và tránh dùng `list.pop(0)` cho hàng đợi lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt qua $n$ phần tử đúng một lần và cộng dồn trường `"kwh"`, trả về $0$ khi danh sách rỗng. |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Vừa duyệt vừa gọi `ds_phien.remove(phien)` làm thay đổi trực tiếp list đầu vào (vi phạm yêu cầu không sửa `ds_phien`) và bỏ sót phần tử ngay sau phần tử bị xoá do chỉ số duyệt bị nhảy cóc. |
| ai_dem_luot | Đúng (nhưng kém tối ưu) | $O(n^2)$ | Trả về đúng kết quả và thứ tự xuất hiện đầu tiên, nhưng với mỗi biển số lại tạo list comprehension và gọi `ds_bien_so.count(bs)` duyệt toàn bộ danh sách khiến độ phức tạp lên tới $O(n^2)$. |
