import json
import urllib.request
import urllib.error
from pathlib import Path

API_URL = "http://localhost:5000/api/service-map"
JSON_PATH = Path(r"C:\Users\Jordan Duberry\Desktop\dop_service_map.json")

def push():
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as r:
        body = json.loads(r.read())
        print(f"OK: {body}")

if __name__ == "__main__":
    push()
