"""Database layer (Student 2): SQLAlchemy instance and the Record model."""

from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Record(db.Model):
    """One saved well-being assessment (one row per valid form submission)."""

    __tablename__ = "records"

    id = db.Column(db.Integer, primary_key=True)

    # Inputs (same six fields as the form)
    age = db.Column(db.Integer, nullable=False)
    sleep_hours = db.Column(db.Float, nullable=False)
    work_hours = db.Column(db.Integer, nullable=False)
    screen_time = db.Column(db.Float, nullable=False)
    exercise_level = db.Column(db.String(20), nullable=False)
    stress_level = db.Column(db.String(20), nullable=False)

    # Output: "Low", "Medium" or "High"
    prediction = db.Column(db.String(20), nullable=False)

    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)

    @property
    def display_id(self):
        """Readable ID such as W001 (same style as the HW1 sample records)."""
        return f"W{self.id:03d}"

    def __repr__(self):
        return f"<Record {self.display_id} {self.prediction}>"
