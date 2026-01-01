from flask import Flask, request, jsonify
from database import get_robot

DB_PATH = "profiles1.json"

app = Flask(__name__)

# ---- Fields that are allowed to be returned to clients ----
# You can change this at any time without touching Unity
EXPOSED_FIELDS = {
    "Robot class",
    "Software",
    "Trust form",
    "Status",
    "How to interact",
}


@app.route("/get_credentials", methods=["POST"])
def get_credentials():
    """
    Request JSON:
    {
        "robot_id": "Kinova Gen3"
    }

    Response JSON:
    {
        "Robot class": "...",
        "Software": "...",
        ...
    }
    """
    data = request.get_json(silent=True)
    if not data or "robot_id" not in data:
        return jsonify({"error": "Missing robot_id"}), 400

    robot_id = data["robot_id"]

    try:
        record = get_robot(DB_PATH, robot_id)
    except KeyError as e:
        print(f"Robot ID {robot_id} not found: {e}")
        return jsonify({"error": "Robot not found"}), 404

    # Filter record to only exposed fields
    filtered = {
        key: value
        for key, value in record.items()
        if key in EXPOSED_FIELDS
    }
    print(f"Returning{jsonify(filtered)}")
    return jsonify(filtered), 200


if __name__ == "__main__":
    # Accessible from Unity on the same machine
    app.run(host="0.0.0.0", port=5000, debug=True)
