# TrafficMind AI - bản demo chạy độc lập

Ứng dụng Flask + Leaflet để tìm đường A→B, so sánh các tuyến OSRM và mô phỏng:
- Kẹt xe
- Tai nạn
- Thi công

## Chạy trên Windows PowerShell

```powershell
cd TRAFFICMIND_AI_DEMO
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Nếu máy chỉ có Python 3.14, thay `py -3.12` bằng `py -3.14`.
Nếu PowerShell chặn kích hoạt môi trường ảo, không cần Activate; dùng trực tiếp `.venv\Scripts\python.exe` như trên.

Mở `http://127.0.0.1:5000`.

## Cách dùng
1. Có thể nhập địa điểm, hoặc bấm **Chọn điểm A/B trực tiếp trên bản đồ** rồi click vị trí muốn ghim. Sau đó bấm **Tìm đường**.
2. Chọn loại sự cố, mức độ và bấm **Thêm sự cố**; hoặc bật chế độ **Đặt sự cố trên bản đồ** rồi click bản đồ.
3. Sự cố chỉ được lưu vào mô phỏng, không tự tính lại tuyến.
4. Bấm **TÌM ĐƯỜNG MỚI** để tạo thêm các phương án đường bộ đi qua những điểm vòng quanh vùng sự cố, yêu cầu OSRM tính đường thực tế qua các điểm trung gian, rồi xếp hạng theo thời gian mô phỏng.
5. Có thể xóa từng sự cố hoặc xóa tất cả.

## Nguồn dữ liệu và giới hạn
- Tìm địa điểm: Nominatim OpenStreetMap.
- Định tuyến: OSRM public demo server.
- Bản đồ nền: OpenStreetMap tiles.
- Các dịch vụ công cộng cần Internet và có thể giới hạn tốc độ/truy cập.
- Phương tiện có 4 lựa chọn: xe máy, tàu hỏa, ô tô, xe buýt. Trong bản demo này, xe máy/ô tô/xe buýt dùng tuyến đường bộ OSRM; tàu hỏa được để chưa khả dụng vì cần nguồn định tuyến đường sắt riêng, không giả làm tuyến đường bộ.
- Sự cố là dữ liệu mô phỏng do người dùng tạo, không phải dữ liệu tai nạn/kẹt xe trực tiếp.
- OSRM trả về tuyến ứng viên; khi có sự cố, ứng dụng còn thử các waypoint ở nhiều phía ngoài bán kính ảnh hưởng và yêu cầu OSRM tính các đường đi qua waypoint đó. Các tuyến được chấm điểm theo mức gần sự cố. Do máy chủ OSRM công cộng và dữ liệu đường thực tế có giới hạn, không thể đảm bảo mọi phương án đều tránh tuyệt đối vùng sự cố; ứng dụng hiển thị các phương án thực sự được máy chủ trả về.

## Thuật toán
- Dijkstra: chọn tuyến có tổng thời gian hiệu dụng thấp nhất trong tập tuyến ứng viên.
- A*: có hàm tìm đường trên đồ thị cục bộ trong `app/routing.py`, dùng heuristic khoảng cách đường chim bay / tốc độ tối đa. Bản đồ thực tế lấy tuyến đường từ OSRM.
- Random Forest: chưa bật trong bản demo này vì cần bộ dữ liệu huấn luyện đã kiểm chứng; không giả lập kết quả ML hoặc báo cáo độ chính xác.
