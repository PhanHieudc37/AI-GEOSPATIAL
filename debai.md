VỊ TRÍ AI GEOSPATIAL  
Bài toán: Nhận diện và phân loại tàu trên ảnh vệ tinh 
Model YOLOv11 được cung cấp 

Mục tiêu 
- Xử lý ảnh vệ tinh dung lượng rất lớn (GeoTIFF).
- Chạy ổn định trên dữ liệu nhiều TB.
- Tối ưu hiệu năng inference của mô hình ứng viên đề xuất.
Task 1 - Xây dựng pipline inference tối ưu độ chính xác 
Ứng viên đề xuất giải pháp end-to-end để phát hiện và (nếu có) phân loại tàu trên ảnh vệ tinh độ phân giải ~0.5–1 m. Ứng viên tự chọn mô hình để huấn luyện trên các bộ dữ liệu phù hợp (ví dụ DOTA, FGSRSC hoặc nguồn tương đương), triển khai inference trên ảnh GeoTIFF lớn và xuất kết quả GeoJSON chuẩn EPSG:4326 chứa danh sách tàu, OBB (oriented bounding box), tọa độ không gian và confidence. 

1. Đầu vào 
- Ảnh vệ tinh dạng GeoTIFF 

2. Đầu ra 
- Dữ liệu GeoJSON (CRS: epsg:4326) chứa các feature với cấu trúc thông tin tối thiểu:
+ id
+ geometry: polygon (OBB)
+ properties: center_lon, center_lat, width_m, height_m, angle_deg, source_image,..

3. Yêu cầu kỹ thuật 
Inference
- Đọc ảnh GeoTIFF
- Tiled inference cho ảnh lớn (config tile size + overlap)
- Chuẩn đầu ra GeoJSON epsg:4326
Mô hình 
- Ứng viên tự đề xuất mô hình ( sử dụng nguồn dữ liệu DOTA, FGSRSC để train)
- Huấn luyện mô hinh baseline và mô hình improved
Cải tiến 
- Data-level (augmentation, fine-tune)
- Model-Level (anchor, OBB head, backbone)
- Inference-level

4. Đánh giá
Ứng viên cần thực hiện so sánh trước và sau tải tiến 
- mAP, Precision, Recall, ..
- Flase positive/missed detection
- Thời gian inference
Task 2 - Xây dựng pipline xử lý dữ liệu lớn 8T trong < 20 giờ
1. Pipeline xử lý batch ảnh lớn 
- 8TB dữ liệu ảnh vệ tinh (~ 2GB/ ảnh) 
- Yêu cầu thời gian xử lý dưới 20 giờ 
Ứng viên cần mô tả hoặc triển khai 
- Chia nhỏ dữ liệu (tiling window, batch processing)
- Xử lý ( multiprocessing, distributed, GPU batch) cho nhiều ảnh / tile
- Cơ chế đọc ảnh tốc độ cao ( rasterio, GDAL, mmap, caching)
- Cơ chế lưu kết quả theo từng phần tránh mất dữ liệu 

2. Thiết kế test case đánh giá pipeline 
Ứng viên cần viết test case mô phỏng chạy từ phần 1
- Test 10GB dữ liệu mẫu 
- Test tốc độ đọc, ghi, xử lý 
- test tố độ inference trung bình (ms/img hoặc tile/s)
- test khả khôi phục khi lỗi (resume check point)

Tài nguyên cung cấp cho ứng viên 
Dataset DOTA, FGSRSC
Ảnh (GeoTIFF) mẫu chạy test 
Dữ liệu output mẫu

Sản phẩm bàn giao 
- Code hoàn chỉnh 
+ Chạy end-to-end
+ Cấu trúc rõ ràng
+ Tối ưu tốc độ + độ chính xác
- Tài liệu chi tiết
+ Hướng dẫn chạy mã
+ Giải thích thiết kế pipeline
+ Phân tích tối ưu đã làm 
+ Đánh gái hiệu năng (speed, accuracy)

 
