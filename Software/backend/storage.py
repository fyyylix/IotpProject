import json
import logging
import os

from config import DATA_DIR, THRESHOLDS_PATH

logger = logging.getLogger("flask-backend")


def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def load_thresholds():
    ensure_data_dir()
    if not os.path.exists(THRESHOLDS_PATH):
        return {}
    try:
        with open(THRESHOLDS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as exc:
        logger.error("Failed to read thresholds: %s", exc)
        return {}


def save_thresholds(data):
    ensure_data_dir()
    with open(THRESHOLDS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)


def _get_threshold_value(payload, *keys):
    for key in keys:
        if key in payload:
            return payload[key]
    raise KeyError("missing keys: %s" % (", ".join(keys)))


def validate_thresholds(payload):
    try:
        min_level = int(_get_threshold_value(payload, "minWaterLevelPct"))
        max_level = int(_get_threshold_value(payload, "maxWaterLevelPct"))
        water_temp = float(_get_threshold_value(payload, "maxWaterTempC", "waterTempMaxC"))
        ambient_temp = float(_get_threshold_value(payload, "maxAmbientTempC", "ambientTempMaxC"))
    except (KeyError, TypeError, ValueError):
        return None, "Invalid threshold values"

    has_alert_mild = "alertMildMin" in payload
    has_alert_critical = "alertCriticalMin" in payload
    has_alert_method = "alertAggregation" in payload
    alert_mild = payload.get("alertMildMin")
    alert_critical = payload.get("alertCriticalMin")
    alert_method = payload.get("alertAggregation")
    if isinstance(alert_mild, str) and not alert_mild.strip():
        alert_mild = None
    if isinstance(alert_critical, str) and not alert_critical.strip():
        alert_critical = None
    if isinstance(alert_method, str) and not alert_method.strip():
        alert_method = None

    if not (0 <= min_level <= 100 and 0 <= max_level <= 100):
        return None, "Water level must be between 0 and 100"
    if min_level >= max_level:
        return None, "Min water level must be less than max water level"
    if not (0 <= water_temp <= 60):
        return None, "Water temp must be between 0 and 60"
    if not (0 <= ambient_temp <= 60):
        return None, "Ambient temp must be between 0 and 60"

    cleaned = {
        "minWaterLevelPct": min_level,
        "maxWaterLevelPct": max_level,
        "maxWaterTempC": water_temp,
        "maxAmbientTempC": ambient_temp,
    }

    if has_alert_mild and alert_mild is None:
        cleaned["alertMildMin"] = None
    elif alert_mild is not None:
        try:
            alert_mild_val = int(alert_mild)
            if 1 <= alert_mild_val <= 30:
                cleaned["alertMildMin"] = alert_mild_val
        except (TypeError, ValueError):
            return None, "Invalid alert mild interval"
    if has_alert_critical and alert_critical is None:
        cleaned["alertCriticalMin"] = None
    elif alert_critical is not None:
        try:
            alert_critical_val = int(alert_critical)
            if 1 <= alert_critical_val <= 30:
                cleaned["alertCriticalMin"] = alert_critical_val
        except (TypeError, ValueError):
            return None, "Invalid alert critical interval"
    if has_alert_method and alert_method is None:
        cleaned["alertAggregation"] = None
    elif alert_method is not None:
        if str(alert_method).lower() not in ("mean", "median"):
            return None, "Invalid alert aggregation"
        cleaned["alertAggregation"] = str(alert_method).lower()

    return cleaned, None
