import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
FEATURES=['study_hours','attendance','prev_score','sleep_hours']

def train_model():
    # Same synthetic data, RNG seed, preprocessing and split as the source notebook's training script.
    rng=np.random.default_rng(42);n=300
    study=rng.uniform(1.,10.,n); attendance=rng.uniform(50.,100.,n); prev=rng.uniform(4.,9.5,n); sleep=rng.uniform(4.5,9.,n)
    noise=rng.normal(0,.45,n)
    final=np.clip(.35*study+.03*attendance+.42*prev+.12*sleep-1.2+noise,0,10).round(2)
    df=pd.DataFrame(dict(study_hours=study.round(1),attendance=attendance.round(1),prev_score=prev.round(2),sleep_hours=sleep.round(1),final_score=final))
    df.loc[[5,20,45],'study_hours']=np.nan;df.loc[[12,60],'sleep_hours']=np.nan
    X_train,X_test,y_train,y_test=train_test_split(df[FEATURES],df.final_score,test_size=.2,random_state=42)
    pipeline=Pipeline([('imputer',SimpleImputer(strategy='median')),('scaler',StandardScaler()),('model',LinearRegression())]);pipeline.fit(X_train,y_train)
    pred=pipeline.predict(X_test)
    return pipeline,dict(r2=round(float(r2_score(y_test,pred)),3),mae=round(float(mean_absolute_error(y_test,pred)),3))

def predict(model,study,attendance,prev,sleep):
    row=pd.DataFrame([[study,attendance,prev,sleep]],columns=FEATURES)
    return float(np.clip(model.predict(row)[0],0,10))
