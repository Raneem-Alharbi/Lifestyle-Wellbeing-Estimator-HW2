"""Prediction hook (Student 3 - ML Model Training & Integration).

Loads the scikit-learn pipeline trained by train_model.py and uses it for
every prediction.

Contract (unchanged, so app.py and the database keep working):
    input : dict with keys age, sleepHours, workHours, screenTime,
            exerciseLevel, stressLevel   (already validated by app.py)
    output: one of the strings "Low", "Medium", "High"
"""

from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).parent / "model" / "wellbeing_model.joblib"

# Loaded once when the app starts. If the file is missing we stop with a clear
# error instead of silently falling back to fake rules.
if not MODEL_PATH.exists():
    raise RuntimeError(
        f"Trained model not found at {MODEL_PATH}. "
        "Run:  python train_model.py data/<dataset>.csv"
    )

_bundle = joblib.load(MODEL_PATH)
_pipeline = _bundle["pipeline"]


def predict_wellbeing(data):
    row = pd.DataFrame([{
        "age": data["age"],
        "sleep_hours": data["sleepHours"],
        "work_hours": data["workHours"],
        "screen_time": data["screenTime"],
        "exercise_level": data["exerciseLevel"],
        "stress_level": data["stressLevel"],
    }])[_bundle["features"]]
    return str(_pipeline.predict(row)[0])
