# Mental Health Lifestyle Estimator

**DS432 – Web Development for Data Science**  
Taibah University

## Project Description

Mental Health Lifestyle Estimator is a Flask-based web application that estimates users' well-being levels based on their daily lifestyle habits.

Users enter their lifestyle information, and the application processes the inputs and provides an estimated well-being level.

The project combines frontend development, backend programming, database integration, and machine learning.

## Project Objectives

- Develop an interactive web application using Flask.
- Apply machine learning to estimate well-being levels.
- Store assessment records using a database.
- Validate user inputs and handle errors.
- Practice frontend and backend integration.
- Test API functionality and application reliability.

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
- **HTML:** Website structure.
- **CSS:** Styling and responsive design.
- **JavaScript:** User interaction and frontend functionality.
- **Machine Learning:** Well-being estimation.
- **Database:** Storing assessment records.
- **Pytest:** Automated testing.
- **REST API:** Backend communication and data handling.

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
│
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
The project includes a trained machine learning model used for well-being estimation.

### 3. Database Integration
The application includes database functionality for managing and storing assessment records.

### 4. REST API
The application provides API functionality for handling requests and processing input data.

### 5. Input Validation
The application checks user inputs and handles invalid values, missing fields, and out-of-range values.

### 6. Testing
Automated tests are included to check API functionality and validate application behavior.

## Well-being Results

The application provides three possible well-being levels:

- Low Well-being
- Medium Well-being
- High Well-being

## How to Run

1. Download and extract the project.
2. Open the project folder.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Flask application:

```bash
python app.py
```

5. Open the application using the local address displayed in the terminal.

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

| Member | Contribution |
|---|---|
| Amaal Ibrahim Madani | Home page (index.html) |
| Rana Abdulaziz Aljehani | About page, README, and team documentation |
| Raneem Saleem AL-Harbi | CSS styling and responsive design |
| Nada Eid Alrashidi | JavaScript and user interaction |
| Bariah Aljhny | Database feature, testing, validation, and ZIP submission |
