import base64
from io import BytesIO
from pathlib import Path
from typing import Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns
from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "student_scores.csv"

app = FastAPI(title="Student Score Dashboard")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def load_and_clean_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    score_cols = ["attendance", "midterm", "final_exam"]
    for col in score_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].median())

    df["total_score"] = (
        0.1 * df["attendance"] + 0.3 * df["midterm"] + 0.6 * df["final_exam"]
    ).round(2)

    def classify(score: float) -> str:
        if score >= 8.5:
            return "Giỏi"
        elif score >= 7.0:
            return "Khá"
        elif score >= 5.0:
            return "Trung bình"
        return "Yếu"

    df["rank"] = df["total_score"].apply(classify)
    return df


def make_seaborn_hist_base64(df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(6.5, 4), dpi=120)
    sns.histplot(df["total_score"], bins=8, kde=True, color="#0b79d0", ax=ax)
    ax.set_title("Phân phối điểm tổng kết (Seaborn)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Điểm tổng kết")
    ax.set_ylabel("Số sinh viên")
    ax.set_xlim(0, 10)
    ax.grid(alpha=0.25)
    plt.tight_layout()

    buf = BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode("utf-8")


def make_plotly_rank_html(df: pd.DataFrame) -> str:
    order = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    counts = df["rank"].value_counts().reindex(order, fill_value=0).reset_index()
    counts.columns = ["Xếp loại", "Số lượng"]

    fig = px.bar(
        counts,
        x="Xếp loại",
        y="Số lượng",
        color="Xếp loại",
        text="Số lượng",
        title="Thống kê xếp loại học lực (Plotly)",
        color_discrete_map={
            "Giỏi": "#10b981",
            "Khá": "#3b82f6",
            "Trung bình": "#f59e0b",
            "Yếu": "#ef4444",
        },
    )
    fig.update_layout(showlegend=False, margin=dict(l=20, r=20, t=45, b=20), height=360)
    return fig.to_html(full_html=False, include_plotlyjs=True)


def compute_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"total_students": 0, "avg_score": 0.0, "pass_rate": 0.0, "max_score": 0.0}
    passed = (df["total_score"] >= 5.0).sum()
    return {
        "total_students": int(len(df)),
        "avg_score": round(float(df["total_score"].mean()), 2),
        "pass_rate": round(float(passed / len(df) * 100), 1),
        "max_score": round(float(df["total_score"].max()), 2),
    }


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request, class_name: Optional[str] = Query(default=None)):
    df_all = load_and_clean_data()
    classes = sorted(df_all["class_name"].unique().tolist())

    if class_name and class_name != "ALL":
        df = df_all[df_all["class_name"] == class_name].copy()
    else:
        class_name = "ALL"
        df = df_all.copy()

    summary = compute_summary(df)
    hist_b64 = make_seaborn_hist_base64(df)
    plotly_html = make_plotly_rank_html(df)
    students = df.to_dict(orient="records")

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "classes": classes,
            "selected_class": class_name,
            "summary": summary,
            "hist_b64": hist_b64,
            "plotly_html": plotly_html,
            "students": students,
        },
    )


@app.get("/api/summary")
async def api_summary(class_name: Optional[str] = Query(default=None)):
    df = load_and_clean_data()
    if class_name and class_name != "ALL":
        df = df[df["class_name"] == class_name]
    return JSONResponse(compute_summary(df))


@app.get("/api/students")
async def api_students(class_name: Optional[str] = Query(default=None)):
    df = load_and_clean_data()
    if class_name and class_name != "ALL":
        df = df[df["class_name"] == class_name]
    return JSONResponse(df.to_dict(orient="records"))


@app.get("/health")
async def health():
    return {"status": "ok"}
