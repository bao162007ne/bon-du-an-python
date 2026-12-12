import base64, io, json, threading
from pathlib import Path
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse, FileResponse
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

BASE=Path(__file__).resolve().parent
app=FastAPI(title='CSV Mini Dashboard')
lock=threading.Lock()
MAX_SIZE=15*1024*1024

def analyze(data, sep, encoding, ctype, cx, cy):
    if len(data)>MAX_SIZE: raise HTTPException(413,'File vượt quá 15 MB')
    if sep not in (',',';','\t') or encoding not in ('utf-8','utf-8-sig','latin1'): raise HTTPException(400,'Thiết lập đọc CSV không hợp lệ')
    try: df=pd.read_csv(io.BytesIO(data),sep=sep,encoding=encoding)
    except Exception as e: raise HTTPException(400,f'Lỗi đọc CSV: {e}')
    cols=df.columns.tolist()
    if not cols: raise HTTPException(400,'File không có cột dữ liệu')
    nums=df.select_dtypes(include='number')
    stats=nums.describe().T[['count','mean','std','min','50%','max']].round(3) if not nums.empty else pd.DataFrame()
    cx=cx if cx in cols else (nums.columns[0] if len(nums.columns) else cols[0]); cy=cy if cy in cols else None
    preview=df.head(10).to_html(index=False,escape=True,border=0)
    stats_html=stats.to_html(escape=True,border=0) if not stats.empty else '<p>Không có cột dữ liệu số.</p>'
    error=''; img=''
    with lock:
        fig,ax=plt.subplots(figsize=(7.5,4.2),dpi=110)
        try:
            if ctype=='Histogram':
                v=pd.to_numeric(df[cx],errors='coerce').dropna()
                if v.empty: raise ValueError('Cột đã chọn không có dữ liệu số')
                ax.hist(v,bins=15,color='#0b79d0',edgecolor='white'); ax.set(xlabel=cx,ylabel='Tần số',title=f'Histogram của {cx}')
            elif ctype=='Boxplot':
                v=pd.to_numeric(df[cx],errors='coerce').dropna()
                if v.empty: raise ValueError('Cột đã chọn không có dữ liệu số')
                ax.boxplot(v,patch_artist=True,boxprops={'facecolor':'#93c5fd'}); ax.set(ylabel=cx,title=f'Boxplot của {cx}')
            elif ctype=='Scatter':
                if cy is None: raise ValueError('Vui lòng chọn thêm cột Y')
                ax.scatter(df[cx],df[cy],color='#059669',alpha=.75); ax.set(xlabel=cx,ylabel=cy,title=f'Scatter: {cx} vs {cy}')
            elif ctype=='Line':
                if cy is None: ax.plot(df[cx],marker='o',color='#2563eb'); ax.set(ylabel=cx,title=f'Line chart của {cx}')
                else: ax.plot(df[cx],df[cy],marker='o',color='#2563eb'); ax.set(xlabel=cx,ylabel=cy,title=f'Line chart: {cx} vs {cy}')
            elif ctype=='Bar':
                if cy is None: v=df[cx].astype(str).value_counts().head(15); ax.set(ylabel='Số lượng',title=f'Tần suất các giá trị của {cx}')
                else: v=df.groupby(cx)[cy].mean().head(15); ax.set(ylabel=f'TB {cy}',title=f'Trung bình {cy} theo {cx}')
                ax.bar(v.index.astype(str),v.values,color='#f59e0b'); plt.xticks(rotation=30,ha='right')
            else: raise ValueError('Loại biểu đồ không hợp lệ')
            ax.grid(alpha=.25); fig.tight_layout(); b=io.BytesIO(); fig.savefig(b,format='png'); img=base64.b64encode(b.getvalue()).decode()
        except Exception as e: error=str(e)
        finally: plt.close(fig)
    return {'rows':len(df),'cols':cols,'x':cx,'y':cy,'preview':preview,'stats':stats_html,'image':img,'chart_error':error}

@app.get('/',response_class=HTMLResponse)
def home():return (BASE/'local_web.html').read_text(encoding='utf-8')
@app.get('/sample.csv')
def sample():return FileResponse(BASE/'sample_sales.csv',media_type='text/csv',filename='sample_sales.csv')
@app.post('/analyze')
def analyze_api(file:UploadFile=File(...),sep:str=Form(','),encoding:str=Form('utf-8'),chart:str=Form('Histogram'),x:str=Form(''),y:str=Form('')):
    return analyze(file.file.read(MAX_SIZE+1),sep,encoding,chart,x,y)


@app.get("/health")
def health():
    return {"status": "ok"}
