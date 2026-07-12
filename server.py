from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

events =[ 
    {"id": 1, "title": "Tech Conference", "date": "2026-07-10"},
    {"id": 2, "title": "Music Festival", "date": "2026-07-31"}
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the Event CATALOG API!"})

@app.route("/events", methods=["GET"])
def get_events():
    return jsonify(events)

@app.route("/events", methods=["POST"])
def create_events():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "Invalid input"}), 400

    new_event = {
        "id": len(events) + 1,
        "title": data["title"],
        "date": data.get("date", "")
    }
    events.append(new_event)
    return jsonify(new_event), 201

if __name__ == "__main__":
    app.run(debug=True)
