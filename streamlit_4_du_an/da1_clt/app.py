from pathlib import Path
import streamlit as st
from ui import page

page("Định lí Giới hạn Trung tâm", "Quan sát phân phối của trung bình mẫu khi kích thước mẫu n tăng dần.", "DA1")
video_path = Path(__file__).resolve().parent / "clt_simulation.mp4"
left, right = st.columns([2,1], gap="large")
with left:
    with st.container(border=True):
        st.subheader("Video mô phỏng")
        if video_path.is_file():
            st.video(video_path.read_bytes(), format="video/mp4")
            st.caption("5.000 lần lấy mẫu cho mỗi kích thước n; phân phối gốc là phân phối mũ (μ = σ = 1).")
        else:
            st.error("Không tìm thấy clt_simulation.mp4. Kiểm tra tệp video trong repository.")
with right:
    with st.container(border=True):
        st.subheader("Cách quan sát")
        st.markdown("""1. So sánh các kích thước mẫu *n* từ nhỏ đến lớn.
2. Quan sát histogram trung bình mẫu qua từng khung hình.
3. Đánh giá xu hướng hội tụ về dạng hình chuông đối xứng.""")
        st.markdown("**Đường đỏ:** phân phối chuẩn lý thuyết.")
        st.latex(r"\bar X\approx\mathcal N(\mu,\sigma^2/n)")
        st.caption("Xấp xỉ khi n đủ lớn và các điều kiện CLT được thỏa mãn.")
