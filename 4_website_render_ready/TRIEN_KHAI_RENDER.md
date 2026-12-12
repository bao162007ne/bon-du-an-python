# Triển khai 4 website trên Render

1. Giải nén ZIP. Tạo một repository GitHub (nên chọn Private).
2. Upload toàn bộ nội dung thư mục giải nén, không upload nguyên file ZIP. Đảm bảo `render.yaml` và 4 thư mục `da*` nằm ở cấp gốc repo.
3. Kiểm tra dữ liệu điểm số là dữ liệu được phép công bố. Tên và lớp trong DA2 đã được thay bằng nhãn ẩn danh, điểm số được giữ nguyên.
4. Kết nối GitHub với Render (Git Deployment Credentials), sau đó gửi URL repo cho ChatGPT hoặc tạo Blueprint trên Dashboard.
5. Blueprint khai báo 4 Web Service Free ở Singapore, dùng các app FastAPI đã kiểm thử cục bộ; DA3 và DA4 vẫn giữ notebook Voilà gốc.
6. Kiểm tra kế hoạch Blueprint và chỉ Apply nếu cả 4 service đúng gói Free. Sau khi deploy Live, kiểm tra từng URL và /health.

Ghi chú: Blueprint đã kiểm tra cú pháp YAML và đường dẫn tại chỗ; chưa được xác thực bằng CLI Render hoặc triển khai thật. Gói Free chia sẻ 750 giờ/tháng/workspace và có cơ chế ngủ khi không hoạt động; kiểm tra giới hạn băng thông và build trong Dashboard.
