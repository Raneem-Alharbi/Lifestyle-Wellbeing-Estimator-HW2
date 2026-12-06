# API Development & Testing (Student 4)

## Files added / changed
- `api.py` (new): Flask Blueprint with `GET /health` and `POST /predict`.
- `app.py` (2 lines added): imports and registers the blueprint. Nothing else changed.
- `tests/test_api.py` (new): 22 automated pytest tests (+1 integration test with the full app).
- `tests/check_deployed.py` (new): checks `/health`, one valid and one invalid `/predict` on any URL (local or deployed).
- `api_evidence/`: screenshots of the test results.

## Endpoints
| Endpoint | Method | Success | Failure |
|---|---|---|---|
| `/health` | GET | 200 `{"status":"ok","model_loaded":true}` | - |
| `/predict` | POST (JSON) | 200 `{"prediction":"Low/Medium/High","input":{...}}` | 400 `{"error":"Invalid input.","details":[...]}` |

Request body for `/predict`:
```json
{"age": 30, "sleepHours": 7.5, "workHours": 40, "screenTime": 4,
 "exerciseLevel": "Moderate", "stressLevel": "Low"}
```
Validation uses the same ranges as the web form: age 18-64 (whole number), sleep 1-12, work/study hours 20-60 (whole number), screen time 2-8, exercise and stress level in Low / Moderate / High. Missing fields, wrong types, true/false, NaN/inf, a body that is not JSON, or a JSON array all return HTTP 400. `/predict` only predicts; it does not save to the database.

## curl examples
```
curl https://<PUBLIC-URL>/health

curl -X POST https://<PUBLIC-URL>/predict -H "Content-Type: application/json" \
  -d '{"age":30,"sleepHours":7.5,"workHours":40,"screenTime":4,"exerciseLevel":"Moderate","stressLevel":"Low"}'

curl -X POST https://<PUBLIC-URL>/predict -H "Content-Type: application/json" \
  -d '{"age":150,"sleepHours":7.5,"workHours":40,"screenTime":4,"exerciseLevel":"Moderate","stressLevel":"Low"}'
# -> HTTP 400
```

## How to test
```
pip install pytest requests
python -m pytest tests -v                          # automated tests
python app.py                                      # in another terminal
python tests/check_deployed.py http://127.0.0.1:5000
python tests/check_deployed.py https://<PUBLIC-URL>   # after deployment
```
(`pytest` and `requests` are only for testing; they are not needed to run the app.)

## Result
Local run: 22 passed, 1 skipped (the skipped test needs Flask-SQLAlchemy, which was not installed in the environment where the API was built; it runs when the full project dependencies are installed).
