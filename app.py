import os
from flask import Flask, request, jsonify

app = Flask(__name__)

VALID_KEYS = set(os.environ.get("VALID_KEYS", "").split(","))

@app.route("/verify")
def verify():
    key = request.args.get("key", "")
    if not key:
        return jsonify({"status": "invalid"}), 400
    if key in VALID_KEYS:
        return jsonify({"status": "valid"}), 200
    return jsonify({"status": "invalid"}), 403

@app.route("/")
def index():
    return "P3nis Key Server", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
