
import math
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for
from sqlalchemy.exc import SQLAlchemyError

from api import api as api_blueprint
from models import Record, db
from predictor import predict_wellbeing

app = Flask(__name__)
app.register_blueprint(api_blueprint)  # adds GET /health and POST /predict

# ---- Database configuration (SQLite file stored in the instance/ folder) ----
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
DB_PATH = Path(app.instance_path) / "wellbeing.db"
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH.as_posix()}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()  # creates the table only if it does not exist yet


def validate_inputs(data):
    errors = []
    validated_data = {}

    rules = {
        "age": ("Age", 18, 64, True),
        "sleepHours": ("Sleep hours", 1, 12, False),
        "workHours": ("Work/study hours", 20, 60, True),
        "screenTime": ("Screen time", 2, 8, False)
    }

    for field, (label, minimum, maximum, integer) in rules.items():
        raw = data.get(field, "").strip()

        if not raw:
            errors.append(f"{label} is required.")
            continue

        try:
            value = float(raw)

            if not math.isfinite(value):
                errors.append(f"{label} must be a valid number.")
                continue

            if integer and not value.is_integer():
                errors.append(f"{label} must be a whole number.")
                continue

            if not minimum <= value <= maximum:
                errors.append(
                    f"{label} must be between {minimum} and {maximum}."
                )
                continue

            validated_data[field] = int(value) if integer else value

        except ValueError:
            errors.append(f"{label} must be a valid number.")

    allowed_levels = ["Low", "Moderate", "High"]

    for field, label in [
        ("exerciseLevel", "Exercise level"),
        ("stressLevel", "Stress level")
    ]:
        value = data.get(field, "")

        if value not in allowed_levels:
            errors.append(f"Please select a valid {label.lower()}.")
        else:
            validated_data[field] = value

    return validated_data, errors


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        data, errors = validate_inputs(request.form)

        # Invalid input: show errors and DO NOT touch the database.
        if errors:
            return render_template("index.html", errors=errors), 400

        record = Record(
            age=data["age"],
            sleep_hours=data["sleepHours"],
            work_hours=data["workHours"],
            screen_time=data["screenTime"],
            exercise_level=data["exerciseLevel"],
            stress_level=data["stressLevel"],
            prediction=predict_wellbeing(data),
        )

        try:
            db.session.add(record)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            app.logger.exception("Could not save the record")
            return render_template(
                "index.html",
                errors=["Could not save your assessment. Please try again."],
            ), 500

        # Post/Redirect/Get: refreshing the page will not save a duplicate.
        return redirect(url_for("home", saved=record.id, _anchor="result"))

    saved_id = request.args.get("saved", type=int)
    if saved_id is not None:
        record = db.session.get(Record, saved_id)
        if record is not None:
            return render_template(
                "index.html",
                success="Inputs validated successfully.",
                record=record,
            )

    return render_template("index.html")


@app.route("/records")
def records():
    all_records = db.session.execute(
        db.select(Record).order_by(Record.id.desc())
    ).scalars().all()
    return render_template("records.html", records=all_records)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
