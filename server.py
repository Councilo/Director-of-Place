from flask import Flask, jsonify, request, send_file
import json
import os
from pathlib import Path

app = Flask(__name__)
DATA_DIR = Path(__file__).parent
JSON_FILE = DATA_DIR / "dop_service_map.json"

@app.get("/api/service-map")
def get_service_map():
    if not JSON_FILE.exists():
        return jsonify({"records": []})
    data = json.loads(JSON_FILE.read_text(encoding="utf-8"))
    if "records" not in data and isinstance(data, list):
        return jsonify({"records": data})
    return jsonify(data)

@app.post("/api/service-map")
def update_service_map():
    payload = request.get_json(force=True)
    if not isinstance(payload, dict) or "records" not in payload:
        return jsonify({"error": "Expected JSON with a 'records' array"}), 400
    JSON_FILE.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return jsonify({"status": "ok", "records": len(payload.get("records", []))})

@app.get("/")
def index():
    return send_file(DATA_DIR / "index.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
