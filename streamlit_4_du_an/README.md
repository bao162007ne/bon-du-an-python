# 4 dự án Python nâng cao – Streamlit Community Cloud

Bản chuyển đổi từ FastAPI và notebook Voilà. Không cần Render, không cần cơ sở dữ liệu hay API key. Bốn ứng dụng độc lập; Python 3.12 là lựa chọn khuyến nghị. Mỗi thư mục có `app.py` và `requirements.txt` riêng; dữ liệu được đọc theo đường dẫn tương đối với tệp Python, không phụ thuộc thư mục hiện hành. Không cần chạy `generate_video.py` khi deploy vì video MP4 đã có sẵn.

## Đưa lên GitHub

1. Giải nén ZIP. Giữ nguyên thư mục `streamlit_4_du_an`.
2. Mở https://github.com/bao162007ne/bon-du-an-python/upload/main (đăng nhập đúng tài khoản bao162007ne).
3. Kéo **thư mục streamlit_4_du_an** vào trang upload và commit vào main. Giữ nguyên thư mục Render cũ.
4. Kiểm tra có `streamlit_4_du_an/da1_clt/app.py` và ba tệp app.py còn lại. Không tải nguyên ZIP lên.

## Deploy trên Streamlit Community Cloud

Mở https://share.streamlit.io/ rồi đăng nhập, kết nối GitHub (bao162007ne). Chọn Create app → Yup, I have an app. Điền thông tin sau, lặp lại cho cả bốn ứng dụng:

Repository: `bao162007ne/bon-du-an-python` ; Branch: `main` ; Python: 3.12 (Advanced settings).

| Dự án | Main file path | App URL tùy chọn (chưa kiểm tra trùng) |
|---|---|---|
| DA1 | streamlit_4_du_an/da1_clt/app.py | bao162007ne-clt |
| DA2 | streamlit_4_du_an/da2_diem_sinh_vien/app.py | bao162007ne-diem-sinh-vien |
| DA3 | streamlit_4_du_an/da3_hoi_quy/app.py | bao162007ne-hoi-quy |
| DA4 | streamlit_4_du_an/da4_csv_dashboard/app.py | bao162007ne-csv-dashboard |

Nhấn Deploy. Nếu tên miền tùy chọn đã được dùng, chọn một tên khác hoặc để Streamlit cấp tự động. Khi ứng dụng chạy, sao chép URL thực tế từ trình duyệt. Nếu gặp lỗi, mở Manage app và lấy log triển khai. Không cung cấp mật khẩu, thông tin thanh toán hoặc token trong chat.

## Chạy thử trên Windows

Cài Python 3.12. Từ thư mục `streamlit_4_du_an`:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r da1_clt/requirements.txt -r da2_diem_sinh_vien/requirements.txt -r da3_hoi_quy/requirements.txt -r da4_csv_dashboard/requirements.txt
.venv\Scripts\python.exe -m streamlit run da1_clt/app.py --server.port 8501
```

Lặp lại lệnh cuối trong các cửa sổ Terminal riêng với `da2_diem_sinh_vien/app.py` (8502), `da3_hoi_quy/app.py` (8503), `da4_csv_dashboard/app.py` (8504).

## Khác biệt so với mã nguồn ban đầu

- DA1 giữ nguyên video mô phỏng và hướng dẫn, bổ sung công thức CLT.
- DA2 giữ công thức và ngưỡng xếp loại, sử dụng bộ dữ liệu đã ẩn danh từ gói Render trước đó (15 bản ghi).
- DA3 huấn luyện lại trên cùng 300 mẫu tổng hợp với seed 42, dùng cùng pipeline thay vì đọc joblib để tránh lỗi tương thích phiên bản. Không phải mô hình đã đánh giá trên dữ liệu thực.
- DA4 biểu đồ tự cập nhật thay cho nút vẽ; bổ sung dữ liệu mẫu mặc định, giữ giới hạn 15 MB và ba cách phân tách/mã hóa.
- Giữ các chức năng dành cho người dùng; không giữ API FastAPI hay giao diện ipywidgets/Voilà ở bản chuyển đổi. Bản Render trên GitHub không bị thay đổi.

## Kiểm thử

Cú pháp tất cả tệp Python đã được kiểm tra. Video được xác nhận H.264 960×540, 11.33 giây. DA2 đã so sánh kết quả với phiên bản cũ cho toàn bộ dữ liệu và từng lớp; DA3 so sánh dự đoán với mô hình joblib cũ; DA4 kiểm tra cả 5 dạng biểu đồ, mã hóa, phân tách, dữ liệu rỗng, giới hạn kích thước và trường hợp chọn cột sai. Chưa kiểm thử runtime Streamlit vì không cài được thư viện trong môi trường kiểm thử. Chưa deploy lên Community Cloud; không có URL đã xác nhận hoạt động.

Tài liệu: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
