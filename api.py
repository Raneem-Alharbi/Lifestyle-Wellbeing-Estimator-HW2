"""JSON API (Student 4 - API Development & Testing).

Two endpoints, registered on the Flask app as a Blueprint:

    GET  /health   -> service status (also confirms the ML model is loaded)
    POST /predict  -> JSON in, JSON prediction out

Example request body for POST /predict:
    {"age": 30, "sleepHours": 7.5, "workHours": 40, "screenTime": 4,
     "exerciseLevel": "Moderate", "stressLevel": "Low"}

The validation ranges are the SAME as the web form (see validate_inputs in
app.py), so the form and the API accept and reject the same values.
Invalid requests return HTTP 400 with {"error": ..., "details": [...]}.
The API only predicts: it never writes to the SQLite database.
"""

import math

from flask import Blueprint, jsonify, request

from predictor import predict_wellbeing

api = Blueprint("api", __name__)

# field: (label, minimum, maximum, must_be_whole_number)
NUMERIC_RULES = {
    "age": ("Age", 18, 64, True),
    "sleepHours": ("Sleep hours", 1, 12, False),
    "workHours": ("Work/study hours", 20, 60, True),
    "screenTime": ("Screen time", 2, 8, False),
}
ALLOWED_LEVELS = ("Low", "Moderate", "High")
LEVEL_FIELDS = {
    "exerciseLevel": "Exercise level",
    "stressLevel": "Stress level",
}


def validate_json_inputs(payload):
    """Return (clean_data, errors) for a decoded JSON object."""
    errors = []
    clean = {}

    for field, (label, minimum, maximum, integer) in NUMERIC_RULES.items():
        if field not in payload or payload[field] in (None, ""):
            errors.append(f"{label} is required.")
            continue

        raw = payload[field]

        # bool is a subclass of int in Python: reject true/false explicitly.
        if isinstance(raw, bool) or not isinstance(raw, (int, float, str)):
            errors.append(f"{label} must be a number.")
            continue

        try:
            value = float(raw)
        except ValueError:
            errors.append(f"{label} must be a valid number.")
            continue

        if not math.isfinite(value):
            errors.append(f"{label} must be a valid number.")
        elif integer and not value.is_integer():
            errors.append(f"{label} must be a whole number.")
        elif not minimum <= value <= maximum:
            errors.append(f"{label} must be between {minimum} and {maximum}.")
        else:
            clean[field] = int(value) if integer else value

    for field, label in LEVEL_FIELDS.items():
        value = payload.get(field)
        if value not in ALLOWED_LEVELS:
            errors.append(
                f"{label} must be one of: {', '.join(ALLOWED_LEVELS)}."
            )
        else:
            clean[field] = value

    return clean, errors


@api.route("/health", methods=["GET"])
def health():
    """Service status. Reaching this code means the model file already loaded
    (predictor.py raises at import time if it is missing)."""
    return jsonify({"status": "ok", "model_loaded": True}), 200


@api.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({
            "error": "Request body must be valid JSON "
                     "(send the header Content-Type: application/json).",
            "details": [],
        }), 400

    if not isinstance(payload, dict):
        return jsonify({
            "error": "JSON body must be an object with the six input fields.",
            "details": [],
        }), 400

    clean, errors = validate_json_inputs(payload)
    if errors:
        return jsonify({"error": "Invalid input.", "details": errors}), 400

    return jsonify({
        "prediction": predict_wellbeing(clean),
        "input": clean,
    }), 200
