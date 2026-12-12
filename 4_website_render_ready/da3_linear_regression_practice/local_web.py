from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import joblib
import numpy as np
import pandas as pd
from pydantic import BaseModel, Field

BASE=Path(__file__).resolve().parent
bundle=joblib.load(BASE/'artifacts/student_score_lr.joblib')
app=FastAPI(title='Du doan diem thi')
class Values(BaseModel):
    study_hours: float=Field(ge=0,le=12)
    attendance: float=Field(ge=0,le=100)
    prev_score: float=Field(ge=0,le=10)
    sleep_hours: float=Field(ge=3,le=10)
@app.post('/predict')
def predict(values:Values):
    data=pd.DataFrame([values.model_dump()])[bundle['features']]
    return {'prediction':round(float(np.clip(bundle['pipeline'].predict(data)[0],0,10)),2),'metrics':bundle['metrics']}
@app.get('/',response_class=HTMLResponse)
def home():
    return (BASE/'local_web.html').read_text(encoding='utf-8')


@app.get("/health")
def health():
    return {"status": "ok"}
