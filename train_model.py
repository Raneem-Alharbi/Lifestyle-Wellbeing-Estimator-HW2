"""Student 3 - ML model training for the Lifestyle Wellbeing Estimator.

Usage (from the project folder):
    python train_model.py data/mental_health_lifestyle.csv

What it does
  1. Loads the dataset CSV and finds the six form columns + the target.
  2. Turns the numeric target (Happiness Score) into Low / Medium / High
     using the 33rd and 66th percentiles (three balanced-ish classes).
  3. Compares two scikit-learn models with 5-fold cross-validation.
  4. Evaluates the best one on a held-out 20 % test set (accuracy, macro-F1,
     confusion matrix) and compares it with a "always guess the most common
     class" baseline.
  5. Saves the trained pipeline to model/wellbeing_model.joblib and the
     evaluation to model/metrics.json + model/model_report.txt.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RANDOM_STATE = 42
CLASSES = ["Low", "Medium", "High"]
LEVELS = ["Low", "Moderate", "High"]

NUMERIC = ["age", "sleep_hours", "work_hours", "screen_time"]
CATEGORICAL = ["exercise_level", "stress_level"]
FEATURES = NUMERIC + CATEGORICAL

# How to recognise each column in the CSV (matched on the lower-cased name).
KEYWORDS = {
    "age": ["age"],
    "sleep_hours": ["sleep"],
    "work_hours": ["work"],
    "screen_time": ["screen"],
    "exercise_level": ["exercise"],
    "stress_level": ["stress"],
    "target": ["happiness", "wellbeing", "well_being", "well-being"],
}

MODEL_DIR = Path(__file__).parent / "model"


def norm(name):
    return re.sub(r"[^a-z0-9]+", " ", str(name).lower()).strip()


def find_columns(df, target_col=None):
    """Map our short names to the real CSV column names."""
    found = {}
    names = {c: norm(c) for c in df.columns}
    for short, words in KEYWORDS.items():
        if short == "target" and target_col:
            found["target"] = target_col
            continue
        hits = [c for c, n in names.items()
                if (n == "age" if short == "age" else any(w in n for w in words))]
        if len(hits) != 1:
            sys.exit(
                f"Could not find exactly one column for '{short}'. "
                f"Candidates: {hits}. All columns: {list(df.columns)}\n"
                "Fix KEYWORDS in train_model.py or pass --target-col."
            )
        found[short] = hits[0]
    return found


def make_target(series):
    """Return (labels, thresholds-or-None)."""
    if pd.api.types.is_numeric_dtype(series):
        p33, p66 = np.percentile(series.dropna(), [100 / 3, 200 / 3])
        labels = np.where(series <= p33, "Low", np.where(series <= p66, "Medium", "High"))
        return pd.Series(labels, index=series.index), {"p33": float(p33), "p66": float(p66)}
    labels = series.astype(str).str.strip().str.title()
    if not set(labels.unique()) <= set(CLASSES):
        sys.exit(f"Target values {sorted(labels.unique())} are not Low/Medium/High.")
    return labels, None


def build_pipeline(model):
    pre = ColumnTransformer([
        ("num", StandardScaler(), NUMERIC),
        ("cat", OneHotEncoder(categories=[LEVELS, LEVELS], handle_unknown="error"), CATEGORICAL),
    ])
    return Pipeline([("prep", pre), ("model", model)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", help="path to the dataset CSV")
    ap.add_argument("--target-col", help="exact name of the target column (optional)")
    args = ap.parse_args()

    raw = pd.read_csv(args.csv)
    print(f"Loaded {len(raw)} rows, {raw.shape[1]} columns.")
    cols = find_columns(raw, args.target_col)
    print("Column mapping:", cols)

    df = pd.DataFrame({short: raw[real] for short, real in cols.items()})
    before = len(df)
    df = df.dropna()
    print(f"Dropped {before - len(df)} rows with missing values.")

    for c in CATEGORICAL:
        df[c] = df[c].astype(str).str.strip().str.title()
        bad = set(df[c].unique()) - set(LEVELS)
        if bad:
            sys.exit(f"Column {c} has unexpected values {sorted(bad)}; expected {LEVELS}.")

    y, thresholds = make_target(df["target"])
    X = df[FEATURES]
    print("Class counts:", y.value_counts().to_dict())

    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE)

    candidates = {
        "LogisticRegression": LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
        "RandomForest": RandomForestClassifier(
            n_estimators=200, max_depth=6, min_samples_leaf=10, random_state=RANDOM_STATE),
    }
    cv = StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE)
    cv_scores = {}
    for name, model in candidates.items():
        s = cross_val_score(build_pipeline(model), X_tr, y_tr, cv=cv, scoring="accuracy")
        cv_scores[name] = float(s.mean())
        print(f"  {name}: CV accuracy = {s.mean():.3f} (+/- {s.std():.3f})")

    best_name = max(cv_scores, key=cv_scores.get)
    best = build_pipeline(candidates[best_name]).fit(X_tr, y_tr)
    pred = best.predict(X_te)

    baseline = DummyClassifier(strategy="most_frequent").fit(X_tr, y_tr)
    base_acc = accuracy_score(y_te, baseline.predict(X_te))

    acc = accuracy_score(y_te, pred)
    f1 = f1_score(y_te, pred, average="macro")
    cm = confusion_matrix(y_te, pred, labels=CLASSES)
    report = classification_report(y_te, pred, labels=CLASSES, zero_division=0)

    metrics = {
        "dataset_rows_used": int(len(df)),
        "train_rows": int(len(X_tr)),
        "test_rows": int(len(X_te)),
        "column_mapping": cols,
        "target_thresholds": thresholds,
        "class_counts": {k: int(v) for k, v in y.value_counts().items()},
        "cv_accuracy": cv_scores,
        "selected_model": best_name,
        "test_accuracy": float(acc),
        "test_macro_f1": float(f1),
        "baseline_most_frequent_accuracy": float(base_acc),
        "confusion_matrix_labels": CLASSES,
        "confusion_matrix": cm.tolist(),
        "sklearn_version": sklearn.__version__,
    }

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump({"pipeline": best, "features": FEATURES, "classes": CLASSES,
                 "sklearn_version": sklearn.__version__},
                MODEL_DIR / "wellbeing_model.joblib")
    (MODEL_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2))
    text = (
        f"Selected model: {best_name}\n"
        f"Test accuracy: {acc:.3f}   Macro-F1: {f1:.3f}\n"
        f"Baseline (always most common class): {base_acc:.3f}\n\n"
        f"Confusion matrix (rows = true, cols = predicted; order {CLASSES}):\n{cm}\n\n"
        f"{report}"
    )
    (MODEL_DIR / "model_report.txt").write_text(text)
    print("\n" + text)
    print("Saved: model/wellbeing_model.joblib, model/metrics.json, model/model_report.txt")


if __name__ == "__main__":
    main()
