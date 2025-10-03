# app.py
from pathlib import Path
from flask import Flask, jsonify, send_from_directory, Response
import mimetypes

ROOT = Path(__file__).resolve().parent
CAL_DIR = (ROOT / "calendars").resolve()

app = Flask(__name__)

# Ensure correct MIME for .ics
mimetypes.add_type("text/calendar; charset=utf-8", ".ics")

@app.get("/names.json")
def names_json():
    """
    Return the list of existing .ics file names (without .ics) from calendars/.
    """
    CAL_DIR.mkdir(parents=True, exist_ok=True)
    names = sorted(p.stem for p in CAL_DIR.glob("*.ics"))
    return jsonify(names)

@app.get("/cal/<path:name>.ics")
def serve_ics(name: str):
    """
    Serve calendars/<name>.ics with proper Content-Type.
    """
    safe_name = Path(name).name + ".ics"
    file_path = CAL_DIR / safe_name
    if not file_path.exists():
        return Response("ICS not found", status=404)
    return send_from_directory(
        CAL_DIR,
        safe_name,
        mimetype="text/calendar; charset=utf-8",
        as_attachment=False
    )

@app.get("/")
def index():
    return send_from_directory(ROOT, "index.html")

if __name__ == "__main__":
    CAL_DIR.mkdir(parents=True, exist_ok=True)
    app.run(host="0.0.0.0", port=5000, debug=True)
