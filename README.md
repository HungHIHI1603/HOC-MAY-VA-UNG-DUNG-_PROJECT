
# TRAFFICMIND AI
### Mô phỏng tìm đường và đánh giá tuyến đường khi có sự cố giao thông

<p align="center">
  <strong>ĐỒ ÁN MÔN HỌC: HỌC MÁY VÀ ỨNG DỤNG</strong>
</p>

<p align="center">
  Nhóm 5 | Năm học 2026–2027
</p>

---

## 1. Giới thiệu dự án

**TrafficMind AI** là ứng dụng web mô phỏng tìm đường và đánh giá tuyến đường trong các tình huống có sự cố giao thông.

Dự án tập trung giải quyết một vấn đề: tuyến đường ngắn nhất chưa chắc là tuyến đường có thời gian di chuyển phù hợp nhất. Khi xuất hiện ùn tắc, tai nạn hoặc công trình thi công, thời gian di chuyển có thể thay đổi.

Hệ thống cho phép người dùng tìm kiếm địa điểm, xem tuyến đường trên bản đồ, tạo các tình huống sự cố mô phỏng và quan sát sự thay đổi của các phương án di chuyển.

**Lưu ý:** Phiên bản hiện tại sử dụng sự cố do người dùng tạo để mô phỏng, không khẳng định có dữ liệu ùn tắc hoặc tai nạn thời gian thực.

## 2. Mục tiêu dự án

- Xây dựng giao diện web hỗ trợ tìm kiếm địa điểm.
- Hiển thị tuyến đường giữa điểm xuất phát và điểm đến.
- Mô phỏng các sự cố giao thông trên bản đồ.
- Tính toán mức độ ảnh hưởng của sự cố đến tuyến đường.
- Đánh giá và sắp xếp các phương án tuyến đường.
- Vận dụng kiến thức đồ thị và thuật toán tìm kiếm vào bài toán giao thông.

## 3. Chức năng chính

| Chức năng | Mô tả |
|---|---|
| Tìm kiếm địa điểm | Nhập tên địa điểm xuất phát và điểm đến |
| Hiển thị bản đồ | Hiển thị bản đồ và các vị trí trên bản đồ |
| Tìm đường | Lấy thông tin tuyến đường giữa hai địa điểm |
| Mô phỏng sự cố | Tạo tình huống ùn tắc, tai nạn hoặc công trình |
| Tính toán ảnh hưởng | Ước lượng thời gian bị ảnh hưởng theo mô hình |
| Đánh giá tuyến đường | So sánh và sắp xếp các phương án theo tiêu chí hệ thống |

## 4. Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Xử lý logic và dữ liệu |
| Flask | Xây dựng máy chủ ứng dụng web |
| HTML | Xây dựng cấu trúc giao diện |
| CSS | Thiết kế giao diện |
| JavaScript | Xử lý tương tác phía trình duyệt |
| Leaflet | Hiển thị bản đồ |
| OpenStreetMap | Cung cấp dữ liệu bản đồ |
| Nominatim | Tìm kiếm địa điểm và tọa độ |
| OSRM | Hỗ trợ tìm tuyến đường |
| Pytest | Kiểm thử chương trình |

## 5. Thuật toán và phương pháp

### 5.1. Mô hình đồ thị

Bài toán tìm đường được biểu diễn dưới dạng đồ thị:

- Đỉnh (Vertex): Đại diện cho vị trí hoặc nút giao thông.
- Cạnh (Edge): Đại diện cho kết nối giữa các vị trí.
- Trọng số (Weight): Đại diện cho chi phí di chuyển, chẳng hạn khoảng cách hoặc thời gian.

### 5.2. Dijkstra

Dijkstra tìm đường đi có tổng trọng số nhỏ nhất từ điểm xuất phát đến các đỉnh khác trong đồ thị có trọng số không âm.

Vai trò: Phương pháp tìm đường và đối chiếu kết quả.

### 5.3. A*

A* sử dụng hàm đánh giá:

`f(n) = g(n) + h(n)`

Trong đó:

- `g(n)`: Chi phí thực tế từ điểm xuất phát đến nút hiện tại.
- `h(n)`: Chi phí ước lượng từ nút hiện tại đến đích.
- `f(n)`: Giá trị đánh giá tổng hợp.

Vai trò: Định hướng quá trình tìm kiếm dựa trên chi phí thực tế và chi phí ước lượng.

### 5.4. RRT

RRT (Rapidly-exploring Random Tree) là phương pháp tìm kiếm dựa trên việc lấy mẫu điểm và mở rộng cây tìm kiếm.

Vai trò: Hỗ trợ mô phỏng quá trình tạo điểm trung gian và phương án tìm kiếm theo thiết kế của hệ thống.

### 5.5. Quick Sort

Quick Sort là thuật toán sắp xếp theo phương pháp chia để trị.

Vai trò: Sắp xếp các phương án theo tiêu chí đánh giá được xác định trong chương trình.

### 5.6. Haversine

Công thức Haversine được sử dụng để ước lượng khoảng cách địa lý giữa hai tọa độ.

Công thức:

`h = sin²(Δφ/2) + cos(φ1) × cos(φ2) × sin²(Δλ/2)`

`d = 2R × arcsin(√h)`

Trong đó:

- `φ1`, `φ2`: Vĩ độ của hai điểm.
- `Δφ`: Chênh lệch vĩ độ.
- `Δλ`: Chênh lệch kinh độ.
- `R`: Bán kính Trái Đất.
- `d`: Khoảng cách địa lý ước lượng.

### 5.7. Mô hình tính thời gian ảnh hưởng

Thời gian di chuyển sau khi tính đến sự cố được mô phỏng theo công thức:

`T_eff = T_base + Σ Δt_k`

Trong đó:

- `T_eff`: Thời gian di chuyển sau khi tính ảnh hưởng.
- `T_base`: Thời gian di chuyển ban đầu.
- `Δt_k`: Thời gian bị ảnh hưởng bởi sự cố thứ k.

Mức ảnh hưởng của sự cố được ước lượng theo công thức:

`Δt_k = α_k × s_k × max(0.25, 1 - d_min,k / r_k)`

Các tham số được xác định theo mô hình của chương trình.

## 6. Quy trình hoạt động

```text
       NGƯỜI DÙNG
            |
            v
  Nhập điểm xuất phát và đích
            |
            v
    Tìm kiếm địa điểm
       (Nominatim)
            |
            v
    Lấy tuyến đường
         (OSRM)
            |
            v
    Hiển thị bản đồ
            |
            v
   Tạo sự cố mô phỏng
            |
            v
  Tính toán mức ảnh hưởng
            |
            v
  Đánh giá các phương án
            |
            v
   Sắp xếp và hiển thị
         kết quả
```

## 7. Cấu trúc thư mục

Cấu trúc dưới đây cần được điều chỉnh theo đúng các tệp thực tế trong repository.

```text
TrafficMind_AI_Web/
│
├── app.py
├── data.py
├── formula.py
├── model.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── tests/
    └── ...
```

## 8. Cài đặt và chạy chương trình

### 8.1. Yêu cầu hệ thống

- Windows, Linux hoặc macOS.
- Python tương thích với các thư viện trong `requirements.txt`.
- pip.
- Trình duyệt web.
- Kết nối Internet để sử dụng dịch vụ bản đồ trực tuyến.

### 8.2. Tải mã nguồn

```bash
git clone https://github.com/HungHIHI1603/TrafficMind_AI_Web.git
```

Di chuyển vào thư mục dự án:

```bash
cd TrafficMind_AI_Web
```

### 8.3. Tạo môi trường ảo

```bash
python -m venv .venv
```

Kích hoạt trên Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 8.4. Cài đặt thư viện

```bash
python -m pip install -r requirements.txt
```

### 8.5. Khởi chạy ứng dụng

Thực hiện lệnh khởi chạy theo đúng tệp chính của phiên bản mã nguồn:

```bash
python app.py
```

Nếu dự án sử dụng tệp khởi chạy khác, cần thay lệnh trên cho phù hợp.

Sau khi máy chủ khởi động thành công, truy cập địa chỉ localhost được hiển thị trong Terminal.

## 9. Hướng dẫn sử dụng

### Bước 1: Mở ứng dụng

Khởi chạy chương trình và truy cập giao diện web bằng trình duyệt.

### Bước 2: Tìm kiếm địa điểm

Nhập địa điểm xuất phát và địa điểm đích vào các ô tìm kiếm.

### Bước 3: Tìm tuyến đường

Thực hiện chức năng tìm đường để hệ thống lấy thông tin tuyến đường và hiển thị trên bản đồ.

### Bước 4: Tạo sự cố mô phỏng

Chọn chức năng tạo sự cố, xác định vị trí và loại sự cố được hỗ trợ.

### Bước 5: Đánh giá lại tuyến đường

Thực hiện tính toán lại để quan sát sự thay đổi của các phương án và thời gian di chuyển ước tính.

### Bước 6: Quan sát kết quả

Theo dõi thông tin tuyến đường, khoảng cách, thời gian và ảnh hưởng của sự cố theo mô hình mô phỏng.

## 10. Kiểm thử và đánh giá

Nhóm sử dụng kiểm thử phần mềm để kiểm tra các thành phần đã xây dựng.

Các nội dung cần kiểm tra:

- Khả năng tìm kiếm địa điểm.
- Khả năng lấy thông tin tuyến đường.
- Khả năng hiển thị bản đồ.
- Khả năng tạo sự cố mô phỏng.
- Khả năng tính toán mức ảnh hưởng.
- Khả năng đánh giá và sắp xếp phương án.

Theo kết quả kiểm thử được nhóm ghi nhận, bộ kiểm thử Pytest có 6/6 trường hợp thành công.

**Lưu ý:** Kết quả này chỉ phản ánh các trường hợp kiểm thử đã thực hiện, không đồng nghĩa với độ chính xác tuyệt đối của toàn bộ ứng dụng.

### 10.1. So sánh thuật toán

| Thuật toán | Đặc điểm | Vai trò |
|---|---|---|
| Dijkstra | Tìm đường theo tổng trọng số | Tìm đường và đối chiếu |
| A* | Sử dụng hàm heuristic | Định hướng tìm kiếm |
| RRT | Mở rộng cây bằng lấy mẫu | Mô phỏng tìm kiếm |
| Quick Sort | Sắp xếp chia để trị | Sắp xếp phương án |
| Haversine | Ước lượng khoảng cách địa lý | Tính khoảng cách đến sự cố |

### 10.2. Nhận xét

Mỗi thuật toán có mục đích và đặc điểm riêng. Dijkstra phù hợp làm phương pháp đối chiếu trên đồ thị có trọng số không âm. A* sử dụng heuristic để định hướng tìm kiếm. RRT có cách tiếp cận dựa trên lấy mẫu. Quick Sort phục vụ sắp xếp, còn Haversine hỗ trợ tính khoảng cách địa lý.

Không thể kết luận thuật toán nào có tốc độ tốt nhất chỉ dựa trên đặc điểm lý thuyết. Việc đánh giá hiệu năng cần được thực hiện trên cùng dữ liệu và điều kiện thử nghiệm.

## 11. Hạn chế

- Sự cố giao thông được tạo thủ công để phục vụ mô phỏng.
- Chưa có nguồn dữ liệu giao thông trực tiếp theo thời gian thực.
- Thời gian ảnh hưởng được ước lượng theo công thức của nhóm.
- Kết quả định tuyến phụ thuộc vào dữ liệu và dịch vụ bên ngoài.
- Cần mở rộng thêm các trường hợp kiểm thử trên nhiều khu vực và tình huống khác nhau.

## 12. Hướng phát triển

- Tích hợp nguồn dữ liệu giao thông thời gian thực.
- Mở rộng các tình huống sự cố.
- Cải thiện phương pháp ước lượng thời gian di chuyển.
- Xây dựng bộ dữ liệu để đánh giá thuật toán.
- Bổ sung chức năng so sánh nhiều tuyến đường.
- Tối ưu giao diện và trải nghiệm người dùng.

## 13. Hình ảnh minh họa

Bổ sung ảnh chụp thực tế của chương trình tại đây.

Ví dụ:

```markdown
![Giao diện chính](docs/images/home.png)

![Kết quả tìm đường](docs/images/route.png)

![Mô phỏng sự cố](docs/images/incident.png)

![Kết quả đánh giá tuyến đường](docs/images/result.png)
```

## 14. Thông tin nhóm thực hiện

| Nội dung | Thông tin |
|---|---|
| Tên đề tài | TrafficMind AI |
| Môn học | Học máy và ứng dụng |
| Giảng viên hướng dẫn | ThS. Nguyễn Thái Anh |
| Nhóm | Nhóm 5 |
| Năm học | 2026–2027 |

### Thành viên

Bổ sung họ tên và mã số sinh viên của các thành viên trong nhóm.

## 15. Tài liệu tham khảo

- [Python Documentation](https://docs.python.org/3/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Leaflet Documentation](https://leafletjs.com/reference.html)
- [OpenStreetMap](https://www.openstreetmap.org/)
- [Nominatim Documentation](https://nominatim.org/release-docs/latest/)
- [OSRM Documentation](https://project-osrm.org/docs/v5.24.0/api/)
- [GitHub Markdown Guide](https://docs.github.com/en/get-started/writing-on-github)

---

<p align="center">
  <strong>TRAFFICMIND AI – NHÓM 5</strong><br>
  Học máy và ứng dụng | 2026–2027
</p>

# TRAFFICMIND AI
### Mô phỏng tìm đường và đánh giá tuyến đường khi có sự cố giao thông

<p align="center">
  <strong>ĐỒ ÁN MÔN HỌC: HỌC MÁY VÀ ỨNG DỤNG</strong>
</p>

<p align="center">
  Nhóm 5 | Năm học 2026–2027
</p>

---

## 1. Giới thiệu dự án

**TrafficMind AI** là ứng dụng web mô phỏng tìm đường và đánh giá tuyến đường trong các tình huống có sự cố giao thông.

Dự án tập trung giải quyết một vấn đề: tuyến đường ngắn nhất chưa chắc là tuyến đường có thời gian di chuyển phù hợp nhất. Khi xuất hiện ùn tắc, tai nạn hoặc công trình thi công, thời gian di chuyển có thể thay đổi.

Hệ thống cho phép người dùng tìm kiếm địa điểm, xem tuyến đường trên bản đồ, tạo các tình huống sự cố mô phỏng và quan sát sự thay đổi của các phương án di chuyển.

**Lưu ý:** Phiên bản hiện tại sử dụng sự cố do người dùng tạo để mô phỏng, không khẳng định có dữ liệu ùn tắc hoặc tai nạn thời gian thực.

## 2. Mục tiêu dự án

- Xây dựng giao diện web hỗ trợ tìm kiếm địa điểm.
- Hiển thị tuyến đường giữa điểm xuất phát và điểm đến.
- Mô phỏng các sự cố giao thông trên bản đồ.
- Tính toán mức độ ảnh hưởng của sự cố đến tuyến đường.
- Đánh giá và sắp xếp các phương án tuyến đường.
- Vận dụng kiến thức đồ thị và thuật toán tìm kiếm vào bài toán giao thông.

## 3. Chức năng chính

| Chức năng | Mô tả |
|---|---|
| Tìm kiếm địa điểm | Nhập tên địa điểm xuất phát và điểm đến |
| Hiển thị bản đồ | Hiển thị bản đồ và các vị trí trên bản đồ |
| Tìm đường | Lấy thông tin tuyến đường giữa hai địa điểm |
| Mô phỏng sự cố | Tạo tình huống ùn tắc, tai nạn hoặc công trình |
| Tính toán ảnh hưởng | Ước lượng thời gian bị ảnh hưởng theo mô hình |
| Đánh giá tuyến đường | So sánh và sắp xếp các phương án theo tiêu chí hệ thống |

## 4. Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Xử lý logic và dữ liệu |
| Flask | Xây dựng máy chủ ứng dụng web |
| HTML | Xây dựng cấu trúc giao diện |
| CSS | Thiết kế giao diện |
| JavaScript | Xử lý tương tác phía trình duyệt |
| Leaflet | Hiển thị bản đồ |
| OpenStreetMap | Cung cấp dữ liệu bản đồ |
| Nominatim | Tìm kiếm địa điểm và tọa độ |
| OSRM | Hỗ trợ tìm tuyến đường |
| Pytest | Kiểm thử chương trình |

## 5. Thuật toán và phương pháp

### 5.1. Mô hình đồ thị

Bài toán tìm đường được biểu diễn dưới dạng đồ thị:

- Đỉnh (Vertex): Đại diện cho vị trí hoặc nút giao thông.
- Cạnh (Edge): Đại diện cho kết nối giữa các vị trí.
- Trọng số (Weight): Đại diện cho chi phí di chuyển, chẳng hạn khoảng cách hoặc thời gian.

### 5.2. Dijkstra

Dijkstra tìm đường đi có tổng trọng số nhỏ nhất từ điểm xuất phát đến các đỉnh khác trong đồ thị có trọng số không âm.

Vai trò: Phương pháp tìm đường và đối chiếu kết quả.

### 5.3. A*

A* sử dụng hàm đánh giá:

`f(n) = g(n) + h(n)`

Trong đó:

- `g(n)`: Chi phí thực tế từ điểm xuất phát đến nút hiện tại.
- `h(n)`: Chi phí ước lượng từ nút hiện tại đến đích.
- `f(n)`: Giá trị đánh giá tổng hợp.

Vai trò: Định hướng quá trình tìm kiếm dựa trên chi phí thực tế và chi phí ước lượng.

### 5.4. RRT

RRT (Rapidly-exploring Random Tree) là phương pháp tìm kiếm dựa trên việc lấy mẫu điểm và mở rộng cây tìm kiếm.

Vai trò: Hỗ trợ mô phỏng quá trình tạo điểm trung gian và phương án tìm kiếm theo thiết kế của hệ thống.

### 5.5. Quick Sort

Quick Sort là thuật toán sắp xếp theo phương pháp chia để trị.

Vai trò: Sắp xếp các phương án theo tiêu chí đánh giá được xác định trong chương trình.

### 5.6. Haversine

Công thức Haversine được sử dụng để ước lượng khoảng cách địa lý giữa hai tọa độ.

Công thức:

`h = sin²(Δφ/2) + cos(φ1) × cos(φ2) × sin²(Δλ/2)`

`d = 2R × arcsin(√h)`

Trong đó:

- `φ1`, `φ2`: Vĩ độ của hai điểm.
- `Δφ`: Chênh lệch vĩ độ.
- `Δλ`: Chênh lệch kinh độ.
- `R`: Bán kính Trái Đất.
- `d`: Khoảng cách địa lý ước lượng.

### 5.7. Mô hình tính thời gian ảnh hưởng

Thời gian di chuyển sau khi tính đến sự cố được mô phỏng theo công thức:

`T_eff = T_base + Σ Δt_k`

Trong đó:

- `T_eff`: Thời gian di chuyển sau khi tính ảnh hưởng.
- `T_base`: Thời gian di chuyển ban đầu.
- `Δt_k`: Thời gian bị ảnh hưởng bởi sự cố thứ k.

Mức ảnh hưởng của sự cố được ước lượng theo công thức:

`Δt_k = α_k × s_k × max(0.25, 1 - d_min,k / r_k)`

Các tham số được xác định theo mô hình của chương trình.

## 6. Quy trình hoạt động

```text
       NGƯỜI DÙNG
            |
            v
  Nhập điểm xuất phát và đích
            |
            v
    Tìm kiếm địa điểm
       (Nominatim)
            |
            v
    Lấy tuyến đường
         (OSRM)
            |
            v
    Hiển thị bản đồ
            |
            v
   Tạo sự cố mô phỏng
            |
            v
  Tính toán mức ảnh hưởng
            |
            v
  Đánh giá các phương án
            |
            v
   Sắp xếp và hiển thị
         kết quả
```

## 7. Cấu trúc thư mục

Cấu trúc dưới đây cần được điều chỉnh theo đúng các tệp thực tế trong repository.

```text
TrafficMind_AI_Web/
│
├── app.py
├── data.py
├── formula.py
├── model.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── tests/
    └── ...
```

## 8. Cài đặt và chạy chương trình

### 8.1. Yêu cầu hệ thống

- Windows, Linux hoặc macOS.
- Python tương thích với các thư viện trong `requirements.txt`.
- pip.
- Trình duyệt web.
- Kết nối Internet để sử dụng dịch vụ bản đồ trực tuyến.

### 8.2. Tải mã nguồn

```bash
git clone https://github.com/HungHIHI1603/TrafficMind_AI_Web.git
```

Di chuyển vào thư mục dự án:

```bash
cd TrafficMind_AI_Web
```

### 8.3. Tạo môi trường ảo

```bash
python -m venv .venv
```

Kích hoạt trên Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 8.4. Cài đặt thư viện

```bash
python -m pip install -r requirements.txt
```

### 8.5. Khởi chạy ứng dụng

Thực hiện lệnh khởi chạy theo đúng tệp chính của phiên bản mã nguồn:

```bash
python app.py
```

Nếu dự án sử dụng tệp khởi chạy khác, cần thay lệnh trên cho phù hợp.

Sau khi máy chủ khởi động thành công, truy cập địa chỉ localhost được hiển thị trong Terminal.

## 9. Hướng dẫn sử dụng

### Bước 1: Mở ứng dụng

Khởi chạy chương trình và truy cập giao diện web bằng trình duyệt.

### Bước 2: Tìm kiếm địa điểm

Nhập địa điểm xuất phát và địa điểm đích vào các ô tìm kiếm.

### Bước 3: Tìm tuyến đường

Thực hiện chức năng tìm đường để hệ thống lấy thông tin tuyến đường và hiển thị trên bản đồ.

### Bước 4: Tạo sự cố mô phỏng

Chọn chức năng tạo sự cố, xác định vị trí và loại sự cố được hỗ trợ.

### Bước 5: Đánh giá lại tuyến đường

Thực hiện tính toán lại để quan sát sự thay đổi của các phương án và thời gian di chuyển ước tính.

### Bước 6: Quan sát kết quả

Theo dõi thông tin tuyến đường, khoảng cách, thời gian và ảnh hưởng của sự cố theo mô hình mô phỏng.

## 10. Kiểm thử và đánh giá

Nhóm sử dụng kiểm thử phần mềm để kiểm tra các thành phần đã xây dựng.

Các nội dung cần kiểm tra:

- Khả năng tìm kiếm địa điểm.
- Khả năng lấy thông tin tuyến đường.
- Khả năng hiển thị bản đồ.
- Khả năng tạo sự cố mô phỏng.
- Khả năng tính toán mức ảnh hưởng.
- Khả năng đánh giá và sắp xếp phương án.

Theo kết quả kiểm thử được nhóm ghi nhận, bộ kiểm thử Pytest có 6/6 trường hợp thành công.

**Lưu ý:** Kết quả này chỉ phản ánh các trường hợp kiểm thử đã thực hiện, không đồng nghĩa với độ chính xác tuyệt đối của toàn bộ ứng dụng.

### 10.1. So sánh thuật toán

| Thuật toán | Đặc điểm | Vai trò |
|---|---|---|
| Dijkstra | Tìm đường theo tổng trọng số | Tìm đường và đối chiếu |
| A* | Sử dụng hàm heuristic | Định hướng tìm kiếm |
| RRT | Mở rộng cây bằng lấy mẫu | Mô phỏng tìm kiếm |
| Quick Sort | Sắp xếp chia để trị | Sắp xếp phương án |
| Haversine | Ước lượng khoảng cách địa lý | Tính khoảng cách đến sự cố |

### 10.2. Nhận xét

Mỗi thuật toán có mục đích và đặc điểm riêng. Dijkstra phù hợp làm phương pháp đối chiếu trên đồ thị có trọng số không âm. A* sử dụng heuristic để định hướng tìm kiếm. RRT có cách tiếp cận dựa trên lấy mẫu. Quick Sort phục vụ sắp xếp, còn Haversine hỗ trợ tính khoảng cách địa lý.

Không thể kết luận thuật toán nào có tốc độ tốt nhất chỉ dựa trên đặc điểm lý thuyết. Việc đánh giá hiệu năng cần được thực hiện trên cùng dữ liệu và điều kiện thử nghiệm.

## 11. Hạn chế

- Sự cố giao thông được tạo thủ công để phục vụ mô phỏng.
- Chưa có nguồn dữ liệu giao thông trực tiếp theo thời gian thực.
- Thời gian ảnh hưởng được ước lượng theo công thức của nhóm.
- Kết quả định tuyến phụ thuộc vào dữ liệu và dịch vụ bên ngoài.
- Cần mở rộng thêm các trường hợp kiểm thử trên nhiều khu vực và tình huống khác nhau.

## 12. Hướng phát triển

- Tích hợp nguồn dữ liệu giao thông thời gian thực.
- Mở rộng các tình huống sự cố.
- Cải thiện phương pháp ước lượng thời gian di chuyển.
- Xây dựng bộ dữ liệu để đánh giá thuật toán.
- Bổ sung chức năng so sánh nhiều tuyến đường.
- Tối ưu giao diện và trải nghiệm người dùng.

## 13. Hình ảnh minh họa

Bổ sung ảnh chụp thực tế của chương trình tại đây.

Ví dụ:

```markdown
![Giao diện chính](docs/images/home.png)

![Kết quả tìm đường](docs/images/route.png)

![Mô phỏng sự cố](docs/images/incident.png)

![Kết quả đánh giá tuyến đường](docs/images/result.png)
```

## 14. Thông tin nhóm thực hiện

| Nội dung | Thông tin |
|---|---|
| Tên đề tài | TrafficMind AI |
| Môn học | Học máy và ứng dụng |
| Giảng viên hướng dẫn | ThS. Nguyễn Thái Anh |
| Nhóm | Nhóm 5 |
| Năm học | 2026–2027 |

### Thành viên

Bổ sung họ tên và mã số sinh viên của các thành viên trong nhóm.

## 15. Tài liệu tham khảo

- [Python Documentation](https://docs.python.org/3/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Leaflet Documentation](https://leafletjs.com/reference.html)
- [OpenStreetMap](https://www.openstreetmap.org/)
- [Nominatim Documentation](https://nominatim.org/release-docs/latest/)
- [OSRM Documentation](https://project-osrm.org/docs/v5.24.0/api/)
- [GitHub Markdown Guide](https://docs.github.com/en/get-started/writing-on-github)

---

<p align="center">
  <strong>TRAFFICMIND AI – NHÓM 5</strong><br>
  Học máy và ứng dụng | 2026–2027
</p>
