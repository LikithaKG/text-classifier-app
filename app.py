from flask import Flask, request, jsonify, send_from_directory
from model import classify_text
import os

app = Flask(__name__, static_folder="public", static_url_path="")

@app.route("/")
def index():
    # Serves public/index.html at the root endpoint
    return send_from_directory(app.static_folder, "index.html")

@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json(silent=True)
    if not data or "text" not in data:
        return jsonify({"error": "Missing 'text' field"}), 400
    result = classify_text(data["text"])
    if "error" in result:
        return jsonify(result), 400
    return jsonify(result)

# Optional: Serve all other static files in /public/ by path (e.g. /style.css)
@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(app.static_folder, path)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
