# Mental Health Lifestyle Estimator

**DS432 – Web Development for Data Science**  
Taibah University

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
The application uses SQLite and Flask-SQLAlchemy to store and manage assessment records.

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

5. Open the local address displayed in the terminal using a web browser.

## Cloud Deployment

The application is deployed using Render.

**Public Application URL:**

https://lifestyle-wellbeing-estimator-hw2.onrender.com

The deployed API was tested successfully:

| Test | Expected Result | Actual Result |
|---|---|---|
| GET /health | HTTP 200 | HTTP 200 |
| POST /predict with valid input | HTTP 200 | HTTP 200 |
| POST /predict with invalid input | HTTP 400 | HTTP 400 |

**Deployment Test Result:** ALL CHECKS PASSED.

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

The team members contributed to different parts of the project, including:

- Flask application development and form validation.
- Database integration and record persistence.
- Machine learning model training and integration.
- REST API development and testing.
- Cloud deployment, documentation, and final submission preparation.

Each member's specific contribution is documented according to the group's task division.
