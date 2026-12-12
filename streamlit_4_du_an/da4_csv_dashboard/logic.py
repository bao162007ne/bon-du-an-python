from io import BytesIO
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
MAX_BYTES=15*1024*1024

def load_csv(data,sep=',',encoding='utf-8'):
    if len(data)>MAX_BYTES: raise ValueError('Tệp vượt quá giới hạn 15 MB.')
    if sep not in (',',';','\t') or encoding not in ('utf-8','utf-8-sig','latin1'): raise ValueError('Thiết lập CSV không hợp lệ.')
    df=pd.read_csv(BytesIO(data),sep=sep,encoding=encoding)
    if len(df.columns)==0 or df.empty: raise ValueError('Tệp không chứa dòng dữ liệu.')
    return df

def describe(df):
    nums=df.select_dtypes(include='number')
    return nums.describe().T[['count','mean','std','min','50%','max']].round(3) if len(nums.columns) else pd.DataFrame()

def make_chart(df,ctype,cx,cy=None):
    if cx not in df or (cy is not None and cy not in df): raise ValueError('Cột đã chọn không tồn tại.')
    fig,ax=plt.subplots(figsize=(7.5,4.2),dpi=110)
    try:
        if ctype in ('Histogram','Boxplot'):
            s=pd.to_numeric(df[cx],errors='coerce').dropna()
            if s.empty: raise ValueError('Cột được chọn không có dữ liệu số.')
            if ctype=='Histogram':
                ax.hist(s,bins=15,color='#0b79d0',edgecolor='white');ax.set(title=f'Histogram của {cx}',xlabel=cx,ylabel='Tần số')
            else:
                ax.boxplot(s,patch_artist=True,boxprops={'facecolor':'#93c5fd'});ax.set(title=f'Boxplot của {cx}',ylabel=cx)
        elif ctype=='Scatter':
            if cy is None: raise ValueError('Vui lòng chọn cột Y cho Scatter.')
            valid=df[[cx,cy]].dropna() if cx!=cy else df[[cx]].dropna()
            ax.scatter(valid[cx],valid[cy],color='#059669',alpha=.75);ax.set(title=f'Scatter: {cx} vs {cy}',xlabel=cx,ylabel=cy)
        elif ctype=='Line':
            if cy is None: ax.plot(df[cx],marker='o',color='#2563eb');ax.set(title=f'Line chart của {cx}',ylabel=cx)
            else: ax.plot(df[cx],df[cy],marker='o',color='#2563eb');ax.set(title=f'Line chart: {cx} vs {cy}',xlabel=cx,ylabel=cy)
        elif ctype=='Bar':
            if cy is None:
                v=df[cx].astype(str).value_counts().head(15);ax.set(title=f'Tần suất các giá trị của {cx}',ylabel='Số lượng')
            else:
                values=pd.to_numeric(df[cy],errors='coerce')
                if not values.notna().any(): raise ValueError('Cột Y phải chứa dữ liệu số để tính trung bình.')
                v=values.groupby(df[cx]).mean().dropna().head(15);ax.set(title=f'Trung bình {cy} theo {cx}',ylabel=f'TB {cy}')
            ax.bar(v.index.astype(str),v.values,color='#f59e0b');ax.tick_params(axis='x',labelrotation=30)
        else: raise ValueError('Loại biểu đồ không hợp lệ.')
        ax.grid(alpha=.25);fig.tight_layout();return fig
    except Exception:
        plt.close(fig);raise
