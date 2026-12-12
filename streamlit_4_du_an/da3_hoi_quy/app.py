import streamlit as st
from ui import page
from logic import train_model,predict

page('Dự đoán Điểm Thi Sinh Viên (Hồi quy Tuyến tính)','Kéo các thanh trượt để xem điểm dự đoán theo thời gian thực.','DA3')
@st.cache_resource
def model_bundle(): return train_model()
model,metrics=model_bundle()
left,right=st.columns([1,1],gap='large')
with left:
    with st.container(border=True):
        st.subheader('Thông số đầu vào')
        study=st.slider('Giờ tự học',0.,12.,5.,.5)
        attendance=st.slider('Chuyên cần (%)',0.,100.,85.,1.)
        prev=st.slider('Điểm kỳ trước',0.,10.,7.,.1)
        sleep=st.slider('Giờ ngủ/ngày',3.,10.,7.,.5)
score=predict(model,study,attendance,prev,sleep)
color='#10b981' if score>=8 else '#2563eb' if score>=5 else '#ef4444'
with right:
    with st.container(border=True):
        st.markdown(f'<div style="background:#fff;border-left:6px solid {color};padding:22px;border-radius:12px;color:#475569"><div>Điểm cuối kỳ dự đoán</div><div style="font-size:3rem;font-weight:800;color:{color}">{score:.2f} / 10</div></div>',unsafe_allow_html=True)
        st.progress(score/10)
        a,b=st.columns(2);a.metric('R² (Test)',f"{metrics['r2']:.3f}");b.metric('MAE (Test)',f"{metrics['mae']:.3f}")
        st.caption('Mô hình hồi quy tuyến tính được huấn luyện trên 300 mẫu mô phỏng với seed 42, không phải dữ liệu sinh viên thực tế.')
with st.expander('Quy trình huấn luyện'):
    st.write('Tạo dữ liệu mô phỏng → chia train/test 80/20 → điền trung vị → chuẩn hóa → hồi quy tuyến tính → đánh giá MAE, R². Giá trị hiển thị được giới hạn trong [0, 10].')
