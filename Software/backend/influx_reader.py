import json
import logging

from influxdb_client import InfluxDBClient

from config import INFLUX_BUCKET, INFLUX_ORG, INFLUX_TOKEN, INFLUX_URL

logger = logging.getLogger("flask-backend")

FIELD_MAP = {
    "esp32_waterTempC": "waterTempC",
    "esp32_waterLevelPct": "waterLevelPct",
    "bme280_ambientTempC": "ambientTempC",
    "bme280_humidityPct": "humidityPct",
    "bme280_pressureHpa": "pressureHpa",
    "outputs_fan_on": "fanOn",
    "safety_shock": "shock",
    "safety_reed": "reedSwitch",
    "system_on": "systemOn",
}


def _build_query(minutes, max_points):
    range_minutes = int(minutes)
    max_points = max(100, int(max_points))
    window_seconds = 0

    fields = " or ".join([f'r._field == "{field}"' for field in FIELD_MAP.keys()])
    range_clause = f'|> range(start: -{range_minutes}m)'
    if range_minutes <= 0:
        range_clause = "|> range(start: 0)"

    query = f'''
from(bucket: "{INFLUX_BUCKET}")
  {range_clause}
  |> filter(fn: (r) => r._measurement == "sensor_snapshot")
  |> filter(fn: (r) => r._field == "raw")
  |> sort(columns: ["_time"], desc: true)
  |> limit(n: {max_points})
  |> sort(columns: ["_time"])
'''
    return query, window_seconds


def fetch_history(minutes, max_points):
    if not INFLUX_TOKEN:
        return [], 0

    client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
    try:
        query_api = client.query_api()
        query, window_seconds = _build_query(minutes, max_points)
        tables = query_api.query(query, org=INFLUX_ORG)
    except Exception as exc:
        logger.error("Influx query failed: %s", exc)
        return [], 0
    finally:
        try:
            client.close()
        except Exception:
            pass

    points = []
    for table in tables:
        for record in table.records:
            raw_value = record.get_value()
            if not isinstance(raw_value, str):
                continue
            try:
                payload = json.loads(raw_value)
            except json.JSONDecodeError:
                continue
            point = {"ts": int(record.get_time().timestamp())}
            esp = payload.get("esp32", {}) or {}
            bme = payload.get("bme280", {}) or {}
            safety = payload.get("safety", {}) or {}
            outputs = payload.get("outputs", {}) or {}
            camera = payload.get("camera", {}) or {}
            point.update(
                {
                    "waterTempC": esp.get("waterTempC"),
                    "waterLevelPct": esp.get("waterLevelPct"),
                    "ambientTempC": bme.get("ambientTempC"),
                    "humidityPct": bme.get("humidityPct"),
                    "pressureHpa": bme.get("pressureHpa"),
                    "fanOn": outputs.get("fan_on"),
                    "buzzerOn": outputs.get("buzzer_state") in ("CONTINUOUS", "BEEP_BEEP"),
                    "shock": safety.get("shock"),
                    "reedSwitch": safety.get("reed"),
                    "systemOn": payload.get("system_on"),
                    "activityScore": camera.get("activityScore"),
                    "activityState": camera.get("activityState"),
                }
            )
            points.append(point)

    return points, window_seconds
