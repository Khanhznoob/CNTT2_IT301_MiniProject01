# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini | https://gemini.google.com/share/<id_chia_se_cua_ban> | Hỗ trợ hoàn thiện và kiểm tra trường hợp biên cho Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py`) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → `40`; `[]` → `0` | Hàm chạy đúng với mọi danh sách phiên sạc (kể cả danh sách rỗng), không làm biến đổi dữ liệu đầu vào và đạt độ phức tạp tối ưu $O(n)$. |
| ai_bo_phien_xong | Sửa | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}]` → kết quả sai là `[{"bien_so": "51K-222.22", ...}]` và list gốc bị mất phần tử đầu | Vừa lặp `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` làm thay đổi list đầu vào và làm lệch con trỏ duyệt khiến phần tử `"xong"` đứng liền sau bị bỏ qua. Đã sửa bằng list comprehension tạo list mới trong $O(n)$. |
| ai_dem_luot | Giữ (ghi chú cải tiến) | `["51K-111.11", "30A-222.22", "51K-111.11"]` → `[("51K-111.11", 2), ("30A-222.22", 1)]` | Trả về đúng bộ `(bien_so, so_luot)` theo đúng thứ tự xuất hiện đầu tiên và tuân thủ ràng buộc không dùng `dict`/`set` (C-03), tuy nhiên cần lưu ý độ phức tạp $O(n^2)$ nếu dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý ban đầu:** Trong hàm `TramSac.xe_den(bien_so_text, pin_text)`, AI gợi ý kiểm tra biển số trùng trước khi chuẩn hoá (`if bien_so_text in self.hang_uu_tien.to_list()`) và ép kiểu pin đơn giản bằng `pin = int(pin_text)`.
- **Lỗi phát hiện:**
  1. Nếu xe `"51K-123.45"` đã nằm trong hàng chờ, sau đó nhân viên nhập `"51k-123.45 "` (viết thường hoặc có dấu cách), việc kiểm tra trùng trước khi gọi `chuan_hoa_bien_so` sẽ không phát hiện ra xe đã có trong hàng.
  2. Nếu truyền giá trị boolean (`True`/`False`) vào `pin_text`, trong Python `int(True)` trả về `1` nên không ném `ValueError` như yêu cầu.
- **Dữ liệu thử làm lộ lỗi:** Gọi `tram.xe_den("51K-123.45", "15")` rồi gọi tiếp `tram.xe_den(" 51k-123.45 ", "50")`; và gọi `tram.xe_den("30A-111.22", True)`.
- **Cách sửa:** Đưa dòng `bien_so = chuan_hoa_bien_so(bien_so_text)` lên đầu tiên trước mọi bước kiểm tra trùng lặp, đồng thời kiểm tra `isinstance(pin_text, bool)` và loại bỏ chuỗi rỗng trước khi ép kiểu `int(str(pin_text).strip())` trong khoảng `0..100`.
