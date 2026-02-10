import base64
import json
import logging
import os
import signal
import sys
import time

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from config import BASIC_AUTH_PASS, BASIC_AUTH_USER, CONTROL_API_KEY, FLASK_PORT, TOPICS
from influx_reader import fetch_history
from influx_writer import InfluxWriter
from mqtt_handler import MqttHandler
from state import AppState
from storage import load_thresholds, save_thresholds, validate_thresholds


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("flask-backend")

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

state = AppState()
influx_writer = InfluxWriter(state)
influx_writer.start()
mqtt_handler = MqttHandler(state, influx_writer, TOPICS)
mqtt_handler.start()

def _auth_failed():
    resp = jsonify({"error": "unauthorized"})
    resp.status_code = 401
    resp.headers["WWW-Authenticate"] = 'Basic realm="Dashboard"'
    return resp


def _check_basic_auth():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Basic "):
        return False
    try:
        encoded = auth.split(" ", 1)[1].strip()
        decoded = base64.b64decode(encoded).decode("utf-8")
        username, password = decoded.split(":", 1)
    except Exception:
        return False
    return username == BASIC_AUTH_USER and password == BASIC_AUTH_PASS


def _check_api_key():
    if not CONTROL_API_KEY:
        return False
    key = request.headers.get("X-API-Key", "")
    return key == CONTROL_API_KEY


@app.before_request
def require_basic_auth():
    if request.path.startswith("/api/") and _check_api_key():
        return None
    if not _check_basic_auth():
        return _auth_failed()
    return None

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_FILES = {
    "index.html",
    "styles.css",
    "app.js",
}


@app.route("/", methods=["GET"])
def serve_index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:filename>", methods=["GET"])
def serve_static(filename):
    if filename not in STATIC_FILES:
        return jsonify({"error": "not found"}), 404
    return send_from_directory(BASE_DIR, filename)




@app.route("/health", methods=["GET"])
def health():
    return jsonify(state.health())


def map_snapshot(snapshot):
    if not isinstance(snapshot, dict):
        return snapshot
    if "esp32" not in snapshot and "bme280" not in snapshot:
        return snapshot

    esp = snapshot.get("esp32", {}) or {}
    bme = snapshot.get("bme280", {}) or {}
    safety = snapshot.get("safety", {}) or {}
    outputs = snapshot.get("outputs", {}) or {}
    thresholds = snapshot.get("thresholds", {}) or {}

    water_level = esp.get("waterLevelPct")
    min_level = thresholds.get("minWaterLevelPct")
    max_level = thresholds.get("maxWaterLevelPct")

    overflow = False
    if water_level is not None and max_level is not None:
        overflow = water_level > max_level

    water_presence = False
    if water_level is not None:
        if min_level is None:
            water_presence = True
        else:
            water_presence = water_level >= min_level

    buzzer_state = outputs.get("buzzer_state")
    buzzer_on = buzzer_state in ("CONTINUOUS", "BEEP_BEEP")

    mapped = {
        "ts": snapshot.get("ts"),
        "waterTempC": esp.get("waterTempC"),
        "waterLevelPct": water_level,
        "ambientTempC": bme.get("ambientTempC"),
        "humidityPct": bme.get("humidityPct"),
        "pressureHpa": bme.get("pressureHpa"),
        "fanOn": outputs.get("fan_on"),
        "buzzerOn": buzzer_on,
        "overflow": overflow,
        "shock": safety.get("shock"),
        "reedSwitch": safety.get("reed"),
        "waterPresence": water_presence,
        "emergencyStop": False,
        "systemOn": snapshot.get("system_on"),
        "buzzerMode": snapshot.get("modes", {}).get("buzzer"),
    }

    if "fish_present" in snapshot:
        mapped["fish_present"] = snapshot.get("fish_present")
    if "activity_score" in snapshot:
        mapped["activity_score"] = snapshot.get("activity_score")

    return mapped


@app.route("/api/sensors", methods=["GET"])
def get_sensors():
    snapshot, _ = state.get_snapshot()
    if snapshot is None:
        return jsonify({"error": "no data"}), 503
    return jsonify(map_snapshot(snapshot))

@app.route("/api/history", methods=["GET"])
def get_history():
    minutes = request.args.get("minutes", "60")
    max_points = request.args.get("max_points", "1200")
    try:
        minutes_int = int(float(minutes))
        max_points_int = int(float(max_points))
    except ValueError:
        return jsonify({"error": "invalid query params"}), 400
    points, window_seconds = fetch_history(minutes_int, max_points_int)
    return jsonify({"points": points, "windowSec": window_seconds})


@app.route("/api/thresholds", methods=["GET"])
def get_thresholds():
    return jsonify(load_thresholds())


@app.route("/api/thresholds", methods=["POST"])
def post_thresholds():
    payload = request.get_json(silent=True) or {}
    if not _check_api_key():
        return jsonify({"error": "forbidden"}), 403
    cleaned, error = validate_thresholds(payload)
    if error:
        return jsonify({"error": error}), 400
    try:
        save_thresholds(cleaned)
    except OSError as exc:
        logger.error("Failed to save thresholds: %s", exc)
        return jsonify({"error": "failed to save thresholds"}), 500
    mqtt_handler.publish(TOPICS["thresholds"], json.dumps(cleaned))
    return jsonify({"ok": True})


def control_state_endpoint(topic_key, field, allowed):
    payload = request.get_json(silent=True) or {}
    if not _check_api_key():
        return jsonify({"error": "forbidden"}), 403
    value = payload.get(field)
    if value not in allowed:
        return jsonify({"error": f"Invalid {field}"}), 400
    mqtt_handler.publish(TOPICS[topic_key], value)
    return jsonify({"ok": True})


@app.route("/api/control/master", methods=["POST"])
def control_master():
    return control_state_endpoint("master", "state", {"ON", "OFF"})


@app.route("/api/control/system", methods=["POST"])
def control_system():
    return control_state_endpoint("system", "state", {"ON", "OFF"})


@app.route("/api/control/buzzer", methods=["POST"])
def control_buzzer():
    return control_state_endpoint("buzzer", "state", {"ON", "OFF", "SILENCE"})

@app.route("/api/control/buzzer/mode", methods=["POST"])
def control_buzzer_mode():
    return control_state_endpoint("buzzer_mode", "mode", {"AUTO", "MANUAL"})

@app.route("/api/control/camera_alert", methods=["POST"])
def control_camera_alert():
    return control_state_endpoint(
        "camera_alert",
        "state",
        {"NORMAL", "WARNING_LOW", "WARNING_HIGH", "CRITICAL_LOW", "CRITICAL_HIGH"},
    )


@app.route("/api/control/alerts/reset", methods=["POST"])
def control_alerts_reset():
    payload = request.get_json(silent=True) or {}
    if not _check_api_key():
        return jsonify({"error": "forbidden"}), 403
    metrics = payload.get("metrics")
    metric = payload.get("metric")
    if metrics is None and metric:
        metrics = [metric]
    if not isinstance(metrics, list) or not metrics:
        return jsonify({"error": "metrics required"}), 400
    cleaned = [str(item) for item in metrics if isinstance(item, str) and item.strip()]
    if not cleaned:
        return jsonify({"error": "metrics required"}), 400
    mqtt_handler.publish(TOPICS["alerts_reset"], json.dumps({"metrics": cleaned}))
    return jsonify({"ok": True, "metrics": cleaned})


@app.route("/api/camera/ingest", methods=["POST"])
def ingest_camera():
    if not _check_api_key():
        return jsonify({"error": "forbidden"}), 403
    payload = request.get_json(silent=True) or {}
    try:
        activity_score = payload.get("activity_score")
        activity_state = payload.get("activity_state")
        fish_present = payload.get("fish_present")
        fps = payload.get("fps")
        ts = payload.get("ts")
    except Exception:
        return jsonify({"error": "invalid payload"}), 400
    if activity_score is None or activity_state is None:
        return jsonify({"error": "activity_score and activity_state required"}), 400
    try:
        ts_val = float(ts) if ts is not None else time.time()
    except Exception:
        ts_val = time.time()
    snapshot = {
        "ts": int(ts_val),
        "camera": {
            "activityScore": activity_score,
            "activityState": activity_state,
            "fishPresent": fish_present,
            "fps": fps,
        },
    }
    influx_writer.enqueue(snapshot, ts_val)
    return jsonify({"ok": True})


@app.route("/api/control/fan", methods=["POST"])
def control_fan():
    return control_state_endpoint("fan", "state", {"ON", "OFF"})


@app.route("/api/control/fan/mode", methods=["POST"])
def control_fan_mode():
    return control_state_endpoint("fan_mode", "mode", {"AUTO", "MANUAL"})


@app.route("/api/control/reed/mode", methods=["POST"])
def control_reed_mode():
    return control_state_endpoint("reed_mode", "mode", {"AUTO", "MANUAL"})


@app.route("/api/control/reed", methods=["POST"])
def control_reed():
    return control_state_endpoint("reed", "state", {"ON", "OFF"})


@app.route("/api/control/shock/mode", methods=["POST"])
def control_shock_mode():
    return control_state_endpoint("shock_mode", "mode", {"AUTO", "MANUAL"})


@app.route("/api/control/shock", methods=["POST"])
def control_shock():
    return control_state_endpoint("shock", "state", {"ON", "OFF"})


def shutdown_handler(signum, frame):
    logger.info("Shutting down...")
    mqtt_handler.stop()
    influx_writer.stop()
    sys.exit(0)


signal.signal(signal.SIGINT, shutdown_handler)
signal.signal(signal.SIGTERM, shutdown_handler)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=FLASK_PORT)
