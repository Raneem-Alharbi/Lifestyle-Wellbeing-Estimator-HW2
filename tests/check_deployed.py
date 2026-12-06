"""Check a running/deployed service (Student 4 -> Student 5).

Usage:   python tests/check_deployed.py https://YOUR-APP.onrender.com
         python tests/check_deployed.py http://127.0.0.1:5000   (local)

Runs: GET /health, one valid POST /predict, one invalid POST /predict (400).
Prints each response so it can be screenshotted for Evidence 4.
(Free hosts sleep: the first request may take ~1 minute, so wait and retry.)
"""
import json
import sys

import requests

VALID = {"age": 30, "sleepHours": 7.5, "workHours": 40, "screenTime": 4,
         "exerciseLevel": "Moderate", "stressLevel": "Low"}
INVALID = dict(VALID, age=150)


def show(title, resp):
    print(f"\n=== {title} ===")
    print(f"HTTP {resp.status_code}")
    print(json.dumps(resp.json(), indent=2))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    base = sys.argv[1].rstrip("/")
    print("Base URL:", base)
    ok = True

    r = requests.get(f"{base}/health", timeout=90)
    show("GET /health (expect 200)", r)
    ok &= r.status_code == 200

    r = requests.post(f"{base}/predict", json=VALID, timeout=90)
    show("POST /predict valid (expect 200)", r)
    ok &= r.status_code == 200 and "prediction" in r.json()

    r = requests.post(f"{base}/predict", json=INVALID, timeout=90)
    show("POST /predict invalid, age=150 (expect 400)", r)
    ok &= r.status_code == 400

    print("\nRESULT:", "ALL CHECKS PASSED" if ok else "SOMETHING FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
