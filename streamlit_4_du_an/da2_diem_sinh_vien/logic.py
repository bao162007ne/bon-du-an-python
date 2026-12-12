from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

DATA_PATH = Path(__file__).resolve().parent / 'student_scores.csv'
ORDER = ['Giỏi', 'Khá', 'Trung bình', 'Yếu']
COLORS = {'Giỏi':'#10b981','Khá':'#3b82f6','Trung bình':'#f59e0b','Yếu':'#ef4444'}

def load_and_clean_data():
    df = pd.read_csv(DATA_PATH)
    for col in ['attendance','midterm','final_exam']:
        df[col] = pd.to_numeric(df[col],errors='coerce')
        df[col] = df[col].fillna(df[col].median())
    df['total_score'] = (0.1*df['attendance']+0.3*df['midterm']+0.6*df['final_exam']).round(2)
    def rank(s):
        return 'Giỏi' if s>=8.5 else 'Khá' if s>=7 else 'Trung bình' if s>=5 else 'Yếu'
    df['rank'] = df['total_score'].apply(rank)
    return df

def compute_summary(df):
    if df.empty: return dict(total_students=0,avg_score=0.,pass_rate=0.,max_score=0.)
    return dict(total_students=len(df),avg_score=round(float(df.total_score.mean()),2),pass_rate=round(float((df.total_score>=5).mean()*100),1),max_score=round(float(df.total_score.max()),2))

def histogram(df):
    fig,ax=plt.subplots(figsize=(6.5,4),dpi=120)
    sns.histplot(df.total_score,bins=8,kde=df.total_score.nunique()>1,color='#0b79d0',ax=ax)
    ax.set(title='Phân phối điểm tổng kết (Seaborn)',xlabel='Điểm tổng kết',ylabel='Số sinh viên',xlim=(0,10))
    ax.grid(alpha=.25);fig.tight_layout();return fig

def rank_chart(df):
    counts=df['rank'].value_counts().reindex(ORDER,fill_value=0).rename_axis('Xếp loại').reset_index(name='Số lượng')
    fig=px.bar(counts,x='Xếp loại',y='Số lượng',color='Xếp loại',text='Số lượng',title='Thống kê xếp loại học lực (Plotly)',color_discrete_map=COLORS,category_orders={'Xếp loại':ORDER})
    fig.update_layout(showlegend=False,margin=dict(l=20,r=20,t=45,b=20),height=360);return fig
