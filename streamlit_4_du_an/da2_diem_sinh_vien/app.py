import streamlit as st
from ui import page
from logic import load_and_clean_data, compute_summary, histogram, rank_chart
import matplotlib.pyplot as plt

page('Dashboard Kết Quả Học Tập','Phân tích điểm số theo lớp bằng Pandas, Seaborn & Plotly','DA2')
@st.cache_data
def get_data(): return load_and_clean_data()
all_data=get_data()
selected=st.selectbox('Chọn lớp',['Tất cả các lớp']+sorted(all_data.class_name.unique().tolist()))
df=all_data if selected=='Tất cả các lớp' else all_data[all_data.class_name==selected]
s=compute_summary(df)
for col,label,value in zip(st.columns(4),['Tổng sinh viên','Điểm trung bình','Tỷ lệ đạt (≥ 5.0)','Điểm cao nhất'],[s['total_students'],f"{s['avg_score']:.2f}",f"{s['pass_rate']:.1f}%",f"{s['max_score']:.2f}"]):
    col.metric(label,value)
a,b=st.columns(2,gap='medium')
with a:
    with st.container(border=True):
        fig=histogram(df);st.pyplot(fig);plt.close(fig)
with b:
    with st.container(border=True): st.plotly_chart(rank_chart(df),use_container_width=True)
st.subheader('Bảng điểm chi tiết')
labels={'student_id':'Mã SV','full_name':'Họ và tên','class_name':'Lớp','attendance':'Chuyên cần','midterm':'Giữa kỳ','final_exam':'Cuối kỳ','total_score':'Tổng kết','rank':'Xếp loại'}
st.dataframe(df.rename(columns=labels),hide_index=True,use_container_width=True)
st.caption('Dữ liệu đã ẩn danh. Điểm thiếu được điền bằng trung vị toàn bộ dữ liệu trước khi lọc lớp. Tổng kết = 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ.')
