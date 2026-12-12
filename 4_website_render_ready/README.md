# Trọn bộ 4 Dự án Thực hành Python Web & Render

## Cấu trúc thư mục
1. `da1_clt_video_web/`: Web mô phỏng Định lí Giới hạn Trung tâm (FastAPI + HTML/CSS + Video MP4).
2. `da2_student_score_dashboard/`: Dashboard điểm sinh viên (FastAPI + Pandas + Seaborn + Plotly).
3. `da3_linear_regression_practice/`: Ứng dụng dự đoán điểm thi Hồi quy tuyến tính (scikit-learn + joblib + ipywidgets + Voilà).
4. `da4_csv_mini_dashboard/`: Mini-dashboard phân tích file CSV (Pandas + Matplotlib + ipywidgets + Voilà).

## Cách chạy nhanh từng dự án (Windows PowerShell)

### Dự án 1 (DA1)
```powershell
cd da1_clt_video_web
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
# Nếu chưa có file static/video/clt_simulation.mp4, chạy 2 lệnh sau:
# pip install numpy matplotlib imageio-ffmpeg
# python generate_video.py
uvicorn main:app --reload
```

### Dự án 2 (DA2)
```powershell
cd da2_student_score_dashboard
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

### Dự án 3 (DA3)
```powershell
cd da3_linear_regression_practice
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python train_model.py
voila app.ipynb
```

### Dự án 4 (DA4)
```powershell
cd da4_csv_mini_dashboard
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
voila dashboard.ipynb
```
(Dùng file `sample_sales.csv` có sẵn để test chức năng upload.)

## Triển khai lên Render
- Đẩy mỗi thư mục dự án lên **1 repository GitHub riêng** sao cho `render.yaml` nằm ở thư mục gốc của repo đó.
- Trên Render, chọn **New > Blueprint**, kết nối repo tương ứng và nhấn **Deploy**.
