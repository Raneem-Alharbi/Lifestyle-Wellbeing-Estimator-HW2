# Dataset & Model Summary (Student 3 - ML Model Training & Integration)

## 1. Dataset
- **Name:** Mental Health Lifestyle Dataset (file `data/mental_health_lifestyle.csv`).
- **Size:** 3000 records, 12 columns, no missing values.
- **Columns used as input features (same six fields as the web form):** Age, Sleep Hours, Work Hours per Week, Screen Time per Day (Hours), Exercise Level (Low/Moderate/High), Stress Level (Low/Moderate/High).
- **Prediction target:** `Happiness Score` (1-10). It is converted into three classes using the 33rd and 66th percentiles: **Low** (score <= 3.90), **Medium** (<= 6.80), **High** (above). Class counts: {'Low': 1011, 'Medium': 1003, 'High': 986}.

## 2. Preparation and training (Scikit-learn)
- Split: 2400 training rows / 600 test rows (80/20, stratified, `random_state=42`).
- Preprocessing: numeric columns scaled with `StandardScaler`; Exercise and Stress one-hot encoded.
- Two models compared with 5-fold cross-validation on the training set: Logistic Regression (0.337) and Random Forest (0.344).
- Selected model: **RandomForest**, saved as `model/wellbeing_model.joblib` (model artifact, scikit-learn 1.9.1).

## 3. Evaluation (held-out test set)
| Metric | Value |
|---|---|
| Test accuracy | **0.337** |
| Macro F1-score | 0.336 |
| Baseline (always predict the most common class) | 0.337 |

Confusion matrix (rows = true class, columns = predicted; order Low, Medium, High):

| | Low | Medium | High |
|---|---|---|---|
| **Low** | 68 | 70 | 64 |
| **Medium** | 66 | 75 | 60 |
| **High** | 67 | 71 | 59 |

## 4. Honest interpretation
The accuracy is about 34 %, which is the same as the baseline and the same as random guessing among three classes. We also checked the data directly: the correlation between Happiness Score and Age, Sleep, Work hours and Screen time is between -0.02 and +0.02, and the average Happiness Score is almost the same for every Stress level (5.34-5.44) and Exercise level (5.29-5.55). In other words, **this dataset does not contain a learnable relationship between the six lifestyle inputs and the happiness score.** The model therefore demonstrates the full ML workflow and its integration into Flask, but it should not be treated as a reliable predictor. A dataset with real signal would be needed for useful predictions.

## 5. Integration in Flask
- `predictor.py` loads `model/wellbeing_model.joblib` once when the app starts and `predict_wellbeing(data)` now returns the model's prediction ("Low", "Medium" or "High") instead of the HW1 rule-based estimate. The function signature is unchanged, so `app.py` and the database (`Record.prediction`) work as before.
- If the model file is missing, the app stops with a clear error instead of silently using fake rules.

## 6. Proof that the real model produces predictions
Outputs of `predict_wellbeing()` loaded from the trained artifact:

| Age | Sleep | Work | Screen | Exercise | Stress | Model prediction |
|---|---|---|---|---|---|---|
| 25 | 8.0 | 35 | 3.0 | High | Low | **Low** |
| 45 | 6.0 | 45 | 5.0 | Moderate | Moderate | **Low** |
| 38 | 4.5 | 55 | 7.5 | Low | High | **High** |

(Also attach a screenshot of the running app showing a saved record with the model's prediction on the Records page.)

## 7. How to reproduce
```
pip install -r requirements.txt
python train_model.py data/mental_health_lifestyle.csv
```
