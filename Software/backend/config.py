import os

MQTT_HOST = os.getenv("MQTT_HOST", "172.20.10.7") # pi ip address
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_USER = os.getenv("MQTT_USER", "flask")
MQTT_PASS = os.getenv("MQTT_PASS", "1234")
MQTT_CLIENT_ID = "flask-backend"

INFLUX_URL = os.getenv("INFLUX_URL", "https://us-east-1-1.aws.cloud2.influxdata.com")
INFLUX_ORG = os.getenv("INFLUX_ORG", "temasek")
INFLUX_BUCKET = os.getenv("INFLUX_BUCKET", "aquaponics")
INFLUX_TOKEN = os.getenv("INFLUX_TOKEN", "uaOsIi8wvjcSNmy0ObzlHgFUccln-QmzuxjjNyvF0UmF9rEogVM7bLxVDsAoABkgYCk-YopzSzpt4WrCgrb1wg==")

FLASK_PORT = int(os.getenv("FLASK_PORT", "5000"))
BASIC_AUTH_USER = os.getenv("BASIC_AUTH_USER", "admin")
BASIC_AUTH_PASS = os.getenv("BASIC_AUTH_PASS", "admin12")
CONTROL_API_KEY = os.getenv("CONTROL_API_KEY", "thisisiotpprojectsixsevensixseven")

SNAPSHOT_TOPIC = "aquaponics/sensors/snapshot"
TOPICS = {
    "master": "aquaponics/control/master",
    "system": "aquaponics/control/system",
    "buzzer": "aquaponics/control/buzzer",
    "buzzer_mode": "aquaponics/control/buzzer/mode",
    "camera_alert": "aquaponics/control/camera_alert",
    "alerts_reset": "aquaponics/control/alerts_reset",
    "fan": "aquaponics/control/fan",
    "fan_mode": "aquaponics/control/fan/mode",
    "reed_mode": "aquaponics/control/reed/mode",
    "reed": "aquaponics/control/reed",
    "shock_mode": "aquaponics/control/shock/mode",
    "shock": "aquaponics/control/shock",
    "thresholds": "aquaponics/control/thresholds",
}

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
THRESHOLDS_PATH = os.path.join(DATA_DIR, "thresholds.json")

QUEUE_MAX = 500
