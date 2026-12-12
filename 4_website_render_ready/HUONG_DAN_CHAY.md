# Chạy 4 website trên Windows

1. Giải nén toàn bộ ZIP vào một thư mục. Nên dùng Python 3.11 hoặc 3.12 và có Internet trong lần cài thư viện đầu tiên.
2. Nhấp đúp `CHAY_4_WEBSITE.bat`. File tự tạo môi trường ảo `.venv`, cài thư viện, huấn luyện lại mô hình và mở 4 tab trình duyệt. Giữ cửa sổ CMD mở. Nhấn Ctrl+C để dừng.
3. Nếu không tự mở tab, truy cập:
   - DA1: http://127.0.0.1:8001/
   - DA2: http://127.0.0.1:8002/
   - DA3: http://127.0.0.1:8003/
   - DA4: http://127.0.0.1:8004/

DA1, DA2 chạy FastAPI gốc. DA3, DA4 mặc định dùng bản giao diện FastAPI bổ sung, với mô hình scikit-learn và Pandas/Matplotlib chạy trên Python thật. Notebook gốc được giữ nguyên. Để chạy đúng phiên bản Voilà + ipywidgets của DA3 và DA4, dùng `CHAY_BAN_GOC_VOILA.bat` thay cho file trên (cần cài thêm Voilà).

## Chạy từ terminal

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-local.txt
.\.venv\Scripts\python.exe run_all.py
```

DA4 có thể thử bằng file `da4_csv_mini_dashboard/sample_sales.csv` hoặc nút Dùng dữ liệu mẫu trên bản FastAPI. Nếu cổng 8001–8004 bị chiếm, dừng chương trình đang dùng cổng đó trước khi chạy.

## Thay đổi so với ZIP ban đầu

- DA1: Tạo và bổ sung video MP4 còn thiếu (H.264, 960×540, 11.33 giây).
- DA2: Nhúng thư viện Plotly vào HTML để không phụ thuộc CDN khi chạy.
- DA3: Huấn luyện lại mô hình; bổ sung bước train_model.py vào lệnh build của Render để mô hình được tạo với phiên bản scikit-learn ở môi trường triển khai. Thêm local_web.py và local_web.html, giữ nguyên app.ipynb.
- DA4: Thêm local_web.py và local_web.html, giữ nguyên dashboard.ipynb. Bỏ cấu hình cho phép Voilà phục vụ mọi tệp từ render.yaml vì không cần thiết cho chức năng upload CSV.
- Bổ sung trình khởi động bốn dự án và các tập tin hướng dẫn.

## Kết quả kiểm thử

Bốn máy chủ phiên bản chạy mặc định đã khởi động trên Linux/Python 3.13 và trả về HTTP 200. Video tải được với MIME video/mp4 và ffprobe xác nhận thông số. DA2 trả đúng dữ liệu 15 sinh viên và 5 sinh viên mỗi lớp. DA3 dự đoán 6.86 -> 8.74 khi tăng số giờ tự học từ 5 lên 10, giữ nguyên các biến còn lại (R² 0.866, MAE 0.368; dữ liệu mô phỏng). DA4 upload file mẫu gồm 9 dòng, 6 cột và tạo thành công cả 5 loại biểu đồ: Histogram, Boxplot, Scatter, Line, Bar. Chưa kiểm thử tương tác giao diện trong Chromium do môi trường kiểm thử chặn truy cập localhost bằng trình duyệt; chưa chạy Voilà gốc do không cài được thư viện; chưa chạy file .bat trên Windows thật. Chưa triển khai lên Render, do chưa có kết nối tài khoản.

## Render

Các file render.yaml vẫn nằm ở từng thư mục dự án, dùng FastAPI cho DA1/DA2 và Voilà cho DA3/DA4. Xem README.md gốc để triển khai bằng các repository riêng. Bản FastAPI bổ sung của DA3/DA4 hiện chỉ dùng cho chạy local, không phải cấu hình Render mặc định. Không công khai dữ liệu sinh viên khi chưa được phép.
