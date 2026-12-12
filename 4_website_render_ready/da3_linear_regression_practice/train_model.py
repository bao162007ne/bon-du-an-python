from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
n_samples = 300

study_hours = rng.uniform(1.0, 10.0, n_samples)
attendance = rng.uniform(50.0, 100.0, n_samples)
prev_score = rng.uniform(4.0, 9.5, n_samples)
sleep_hours = rng.uniform(4.5, 9.0, n_samples)

noise = rng.normal(0, 0.45, n_samples)
final_score = (
    0.35 * study_hours
    + 0.03 * attendance
    + 0.42 * prev_score
    + 0.12 * sleep_hours
    - 1.2
    + noise
)
final_score = np.clip(final_score, 0.0, 10.0).round(2)

df = pd.DataFrame({
    "study_hours": study_hours.round(1),
    "attendance": attendance.round(1),
    "prev_score": prev_score.round(2),
    "sleep_hours": sleep_hours.round(1),
    "final_score": final_score,
})

df.loc[[5, 20, 45], "study_hours"] = np.nan
df.loc[[12, 60], "sleep_hours"] = np.nan

features = ["study_hours", "attendance", "prev_score", "sleep_hours"]
X = df[features]
y = df["final_score"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LinearRegression()),
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

artifact_dir = Path("artifacts")
artifact_dir.mkdir(exist_ok=True)
artifact_path = artifact_dir / "student_score_lr.joblib"

bundle = {
    "pipeline": pipeline,
    "features": features,
    "metrics": {"mae": round(float(mae), 3), "r2": round(float(r2), 3)},
}
joblib.dump(bundle, artifact_path)
print(f"Đã lưu mô hình tại {artifact_path} | MAE = {mae:.3f}, R2 = {r2:.3f}")
