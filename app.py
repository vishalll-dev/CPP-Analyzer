import json
import os
import platform
import subprocess
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CPP_BINARY = os.path.join(
    BASE_DIR, "prime_logic.exe" if platform.system() == "Windows" else "prime_logic"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    raw_num = data.get("number")

    try:
        num = int(raw_num)
    except (TypeError, ValueError):
        return jsonify({"error": "Kripya ek valid integer number enter karein."}), 400

    if num < 1 or num > 1_000_000_000:
        return jsonify({"error": "Number 1 se 1,000,000,000 ke beech hona chahiye."}), 400

    if not os.path.exists(CPP_BINARY):
        return jsonify({
            "error": "C++ binary nahi mili. Pehle prime_logic.cpp ko compile karein."
        }), 500

    try:
        result = subprocess.run(
            [CPP_BINARY, str(num)],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return jsonify({"error": "C++ calculation timeout ho gaya."}), 504

    if result.returncode != 0:
        return jsonify({"error": result.stdout.strip() or "C++ execution error"}), 400

    try:
        cpp_data = json.loads(result.stdout.strip())
    except json.JSONDecodeError:
        return jsonify({"error": "C++ se invalid response aaya."}), 500

    return jsonify(cpp_data)


if __name__ == "__main__":
    app.run(debug=True, port=5000)



# cpp_flask_prime/
# ├── app.py              # Python Flask server + C++ executable call
# ├── prime_logic.cpp     # C++ logic (compiled into prime_logic / prime_logic.exe)
# └── templates/
#     └── index.html      # HTML + CSS + JavaScript UI

