# Mental Health Lifestyle Estimator

**DS432 – Web Development for Data Science – Homework 2 (Section F1)**  
Taibah University – College of Computer Science and Engineering

## Project Description

Mental Health Lifestyle Estimator is a Flask-based web application that estimates users' well-being levels based on their daily lifestyle habits.

Users enter their lifestyle information, and the application processes the inputs using a trained machine learning model to provide an estimated well-being level.

The project combines frontend development, backend programming, database integration, machine learning, and REST API functionality.

## Project Objectives

- Develop an interactive web application using Flask.
- Apply machine learning to estimate well-being levels.
- Store assessment records using a database.
- Validate user inputs and handle errors.
- Integrate frontend and backend components.
- Develop and test REST API endpoints.
- Deploy the application to a cloud platform.

## User Inputs

The application uses six inputs:

1. Age
2. Sleep Hours per Night
3. Work or Study Hours per Week
4. Screen Time per Day
5. Exercise Level
6. Stress Level

## Technologies Used

- **Python:** Backend development and machine learning.
- **Flask:** Web application framework.
- **Flask-SQLAlchemy:** Database integration.
- **SQLite:** Local database for storing assessment records.
- **HTML:** Website structure.
- **CSS:** Styling and responsive design.
- **JavaScript:** Frontend interaction.
- **Scikit-learn:** Machine learning model development.
- **Joblib:** Saving and loading the trained model.
- **Pytest:** Automated testing.
- **REST API:** Backend communication and prediction requests.
- **Render:** Cloud deployment platform.

## Project Structure

```text
Lifestyle-Wellbeing-Estimator-HW2/
│
├── app.py
├── api.py
├── models.py
├── predictor.py
├── train_model.py
├── requirements.txt
├── README.md
├── Evidence_Documentation.pdf
│
├── data/
├── model/
│   ├── metrics.json
│   ├── model_report.txt
│   └── wellbeing_model.joblib
│
├── tests/
│   ├── test_api.py
│   └── check_deployed.py
│
├── api_evidence/
├── evidence_images/
├── script_images/
├── docs/
│
├── static/
│   ├── images/
│   ├── script.js
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── about.html
│   └── records.html
│
└── instance/
    └── wellbeing.db
```

## Main Features

### 1. Well-being Estimation

Users enter their lifestyle information to receive an estimated well-being level.

### 2. Machine Learning Model

The application uses a trained machine learning model to generate well-being predictions.

### 3. Database Integration

The application uses SQLite and Flask-SQLAlchemy to store and manage assessment records locally.

### 4. REST API

The application provides the following endpoints:

- `GET /health`: Checks the service status and model availability.
- `POST /predict`: Receives lifestyle information in JSON format and returns a prediction.

### 5. Input Validation

The application validates user inputs and handles missing fields and invalid values.

### 6. Testing

Automated tests and API checks are included to verify application functionality and input validation.

## Well-being Results

The application provides three possible well-being levels:

- Low
- Medium
- High

## Dataset and Model Summary

- **Dataset:** Mental Health Lifestyle Dataset (`data/mental_health_lifestyle.csv`), 3000 rows, no missing values.
- **Input features (same six form fields):** Age, Sleep Hours, Work/Study Hours per Week, Screen Time per Day, Exercise Level (Low/Moderate/High), Stress Level (Low/Moderate/High).
- **Prediction target:** `Happiness Score`, converted into three classes using the 33rd/66th percentiles: **Low**, **Medium**, **High**.
- **Model:** scikit-learn pipeline (StandardScaler + OneHotEncoder). Logistic Regression and Random Forest were compared with 5-fold cross-validation; **Random Forest** was selected and saved as `model/wellbeing_model.joblib` (loaded by `predictor.py` when Flask starts).
- **Evaluation (20% held-out test set, 600 rows):** accuracy **0.337**, macro-F1 0.336. The majority-class baseline is also 0.337.
- **Note:** the accuracy equals the baseline because this demonstration dataset has almost no relationship between the six inputs and the happiness score (correlations about ±0.02). The model demonstrates the full ML workflow and its integration in Flask and the API; it is not a reliable predictor. Details: `docs/Model_Summary_Student3.md`.
- **Retrain:** `python train_model.py data/mental_health_lifestyle.csv`

## How to Run Locally

1. Download and extract the project.
2. Open a terminal inside the project folder.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Flask application:

```bash
python app.py
```

5. Open the local address displayed in the terminal (normally `http://127.0.0.1:5000`) using a web browser.
6. Saved records are stored in `instance/wellbeing.db` (created automatically) and remain after stopping and restarting Flask.

To run the automated tests (23 tests):

```bash
pip install pytest requests
python -m pytest tests -v
```

## Cloud Deployment

The application is deployed using Render.

**Public Application URL:**

https://lifestyle-wellbeing-estimator-hw2.onrender.com/

The deployed API was tested successfully:

| Test | Expected Result | Actual Result |
|---|---|---|
| GET /health | HTTP 200 | HTTP 200 |
| POST /predict with valid input | HTTP 200 | HTTP 200 |
| POST /predict with invalid input | HTTP 400 | HTTP 400 |

**Deployment Test Result: ALL CHECKS PASSED.**

## Evidence

`Evidence_Documentation.pdf` (in the project root) contains the required evidence: Flask + database, invalid input rejected, persistence after restart, and ML + cloud deployment (public URL, `/health`, valid `/predict`, invalid `/predict` = 400). All data are dummy/sample data.

## Important Note

This application provides estimated well-being levels for educational purposes only. It is not a medical diagnostic tool.

## Group Members

| Member Name | University ID |
|---|---|
| Amaal Ibrahim Madani | 4453972 |
| Rana Abdulaziz Aljehani | 4454698 |
| Raneem Saleem AL-Harbi | 4453591 |
| Nada Eid Alrashidi | 4455082 |
| Bariah Aljhny | 4452522 |

## Team Contributions

| Member | ID | Role | Contribution |
|---|---|---|---|
| Rana Abdulaziz Aljehani | 4454698 | Flask & Form Validation | Converted the HW1 website into a Flask app (routes and templates); kept Home/About, styling and navigation; form submitted with POST; server-side validation with clear error messages (`app.py`, `templates/`). Evidence 2 (invalid input). |
| Nada Eid Alrashidi | 4455082 | SQLite & Database Persistence | Flask-SQLAlchemy with SQLite; `Record` model (`models.py`); saves valid records only; Records page using database queries; tested persistence after stopping and restarting Flask. Evidence 1 and 3. |
| Bariah Aljhny | 4452522 | ML Model Training & Integration | Chose the dataset; defined input features and target; trained, evaluated and saved the scikit-learn model (`train_model.py`, `model/`); integrated it into Flask (`predictor.py`) replacing the HW1 simulated result; Dataset & Model Summary. |
| Amaal Ibrahim Madani | 4453972 | API Development & Testing | `GET /health` and `POST /predict` (JSON) with validation and HTTP 400 for invalid requests (`api.py`); automated tests and deployed-URL check (`tests/`); API test evidence. |
| Raneem Saleem AL-Harbi | 4453591 | Deployment & Documentation | `requirements.txt` and Render deployment; public URL; tested `/health` and `/predict` after deployment; README and Evidence PDF; organized files and final ZIP. Evidence 4. |

All members reviewed the full application and agreed on the input names and validation ranges used by the form, the database, the model and the API.
