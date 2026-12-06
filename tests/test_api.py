"""API tests (Student 4). Run from the project folder:  python -m pytest tests -v

The API tests build a small Flask app that registers only the API blueprint,
so they run without touching the SQLite database. The last test also checks
that the real app.py exposes the same routes (skipped if Flask-SQLAlchemy is
not installed).
"""
import sys
from pathlib import Path

import pytest
from flask import Flask

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from api import api as api_blueprint  # noqa: E402

VALID = {"age": 30, "sleepHours": 7.5, "workHours": 40, "screenTime": 4,
         "exerciseLevel": "Moderate", "stressLevel": "Low"}


@pytest.fixture()
def client():
    app = Flask(__name__)
    app.register_blueprint(api_blueprint)
    return app.test_client()


def bad(**changes):
    body = dict(VALID)
    for k, v in changes.items():
        if v is KeyError:
            body.pop(k)
        else:
            body[k] = v
    return body


def test_health_ok(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok", "model_loaded": True}


def test_predict_valid_request(client):
    r = client.post("/predict", json=VALID)
    assert r.status_code == 200
    data = r.get_json()
    assert data["prediction"] in {"Low", "Medium", "High"}
    assert data["input"]["age"] == 30


def test_predict_accepts_numeric_strings(client):
    r = client.post("/predict", json=bad(age="30", sleepHours="7.5"))
    assert r.status_code == 200


def test_invalid_out_of_range_returns_400(client):
    r = client.post("/predict", json=bad(age=150))
    assert r.status_code == 400
    assert "Age must be between 18 and 64." in r.get_json()["details"]


@pytest.mark.parametrize("body", [
    bad(age=KeyError),                 # missing field
    bad(sleepHours=0.5),               # below minimum
    bad(workHours=61),                 # above maximum
    bad(screenTime=9),
    bad(age=30.5),                     # must be whole number
    bad(age="abc"),                    # not a number
    bad(age=True),                     # boolean is not a number
    bad(age=None),
    bad(exerciseLevel="Extreme"),      # not an allowed level
    bad(stressLevel=KeyError),
    bad(sleepHours="nan"),             # non-finite
    bad(sleepHours="inf"),
    {},                                # empty object
])
def test_invalid_bodies_return_400(client, body):
    r = client.post("/predict", json=body)
    assert r.status_code == 400
    assert r.get_json()["error"]


def test_not_json_returns_400(client):
    r = client.post("/predict", data="age=30", content_type="text/plain")
    assert r.status_code == 400


def test_malformed_json_returns_400(client):
    r = client.post("/predict", data="{bad json", content_type="application/json")
    assert r.status_code == 400


def test_json_array_returns_400(client):
    r = client.post("/predict", json=[1, 2, 3])
    assert r.status_code == 400


def test_predict_rejects_get(client):
    assert client.get("/predict").status_code == 405


def test_api_boundaries_accepted(client):
    r = client.post("/predict", json=bad(age=18, sleepHours=1, workHours=20, screenTime=2))
    assert r.status_code == 200
    r = client.post("/predict", json=bad(age=64, sleepHours=12, workHours=60, screenTime=8))
    assert r.status_code == 200


def test_full_app_integration(tmp_path):
    pytest.importorskip("flask_sqlalchemy")
    import app as real_app
    c = real_app.app.test_client()
    assert c.get("/health").status_code == 200
    assert c.post("/predict", json=VALID).status_code == 200
    assert c.post("/predict", json=bad(age=150)).status_code == 400
    assert c.get("/").status_code == 200
    assert c.get("/records").status_code == 200
