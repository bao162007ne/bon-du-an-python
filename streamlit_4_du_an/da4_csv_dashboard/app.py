from pathlib import Path
import streamlit as st
from ui import page
from logic import load_csv,describe,make_chart,MAX_BYTES
import matplotlib.pyplot as plt

page('Mini-Dashboard Phân Tích Dữ Liệu CSV','Tải lên tệp CSV (tối đa 15 MB) để xem bảng dữ liệu, thống kê mô tả và trực quan hóa.','DA4')
sample=Path(__file__).resolve().parent/'sample_sales.csv'
with st.container(border=True):
    uploaded=st.file_uploader('Chọn file CSV',type=['csv'],help='Tệp tối đa 15 MB. Không tải dữ liệu nhạy cảm.')
    a,b=st.columns(2)
    sep=a.selectbox('Phân cách',[',',';','\t'],format_func=lambda x:{',':'Dấu phẩy (,)',';':'Dấu chấm phẩy (;)','\t':'Tab'}[x])
    encoding=b.selectbox('Encoding',['utf-8','utf-8-sig','latin1'])
    st.download_button('Tải CSV mẫu',sample.read_bytes(),file_name='sample_sales.csv',mime='text/csv')
    use_sample=st.checkbox('Dùng dữ liệu mẫu nếu chưa tải tệp',value=True)
if uploaded is None and not use_sample: st.info('Hãy chọn tệp CSV.');st.stop()
try:
    data=uploaded.getvalue() if uploaded else sample.read_bytes()
    df=load_csv(data,sep,encoding) if uploaded else load_csv(data)
except Exception as exc:
    st.error(f'Lỗi đọc CSV: {exc}');st.stop()
name=uploaded.name if uploaded else sample.name
st.success(f'Đã tải {name} ({len(df):,} dòng, {len(df.columns)} cột).')
cols=list(df.columns);nums=list(df.select_dtypes(include='number').columns)
with st.container(border=True):
    a,b,c=st.columns(3)
    typ=a.selectbox('Loại biểu đồ',['Histogram','Boxplot','Scatter','Line','Bar'])
    cx=b.selectbox('Cột X / Chính',cols,index=cols.index(nums[0]) if nums else 0)
    cy=c.selectbox('Cột Y (phụ)',[None]+cols,format_func=lambda v:'(Không chọn)' if v is None else str(v))
    st.caption('Biểu đồ tự cập nhật khi thay đổi lựa chọn.')
plot,stats,preview=st.tabs(['Biểu đồ trực quan','Thống kê mô tả','Xem trước dữ liệu'])
with plot:
    try:
        fig=make_chart(df,typ,cx,cy);st.pyplot(fig);plt.close(fig)
    except Exception as exc: st.warning(f'Không thể vẽ biểu đồ: {exc}')
with stats:
    st.subheader('Thống kê mô tả (Các cột số)')
    d=describe(df)
    if d.empty: st.info('Không có cột dữ liệu số trong tệp này.')
    else: st.dataframe(d,use_container_width=True)
with preview:
    st.subheader('10 dòng dữ liệu đầu tiên');st.dataframe(df.head(10),hide_index=True,use_container_width=True)
