#!/usr/bin/env python3
from dataclasses import dataclass
import threading
import time
import json
from collections import deque

import RPi.GPIO as GPIO
import paho.mqtt.client as mqtt

from esp32_read import read_values, init_serial, close_serial, PORT as ESP32_PORT, BAUD as ESP32_BAUD
from bme_280 import read_bme, init_bme, close_bme, DEFAULT_I2C_ADDRESS, DEFAULT_I2C_BUS
from push_button import setup_button, cleanup_button
from reed_switch import setup_reed, cleanup_reed, read_reed_active
from shock_sensor import setup_shock, cleanup_shock
from buzzer import setup_buzzer, buzzer_on, buzzer_off, cleanup_buzzer
from rgb import setup_rgb, set_red, set_green, set_blue, rgb_off, cleanup_rgb
from relay_fan import setup_fan, fan_on, fan_off, cleanup_fan


@dataclass
class ControllerConfig:
    mqtt_host: str
    mqtt_port: int
    mqtt_client_id: str
    mqtt_user: str
    mqtt_pass: str
    mqtt_pub_topic: str
    mqtt_sub_topic: str
    button_bounce_ms: int = 200
    reed_bounce_ms: int = 50
    shock_bounce_ms: int = 50
    shock_active_window: float = 1.0


class HardwareController:
    def __init__(self, config: ControllerConfig):
        self.config = config
        self.state_lock = threading.Lock()
        self.stop_event = threading.Event()
        self.sample_history = deque()
        self.pending_reset_metrics = set()
        self.metric_breach_start = {
            "waterTemp": None,
            "ambientTemp": None,
            "waterLevel": None,
        }
        self.metric_reset_ts = {
            "waterTemp": 0.0,
            "ambientTemp": 0.0,
            "waterLevel": 0.0,
        }
        self.state = {
            "system_on": True,
            "esp32_temp_c": None,
            "esp32_water_pct": None,
            "esp32_last_update": None,
            "bme_temp_c": None,
            "bme_humidity": None,
            "bme_pressure": None,
            "reed_active": False,
            "reed_mode": "AUTO",
            "reed_manual_active": False,
            "last_shock_time": 0.0,
            "shock_mode": "AUTO",
            "shock_manual_active": False,
            "buzzer_mode": "OFF",
            "buzzer_control_mode": "AUTO",
            "buzzer_manual_on": False,
            "fan_on": False,
            "fan_mode": "AUTO",
            "rgb_mode": "GREEN",
            "thresholds": {
                "minWaterLevelPct": None,
                "maxWaterLevelPct": None,
                "maxWaterTempC": None,
                "maxAmbientTempC": None,
                "alertMildMin": None,
                "alertCriticalMin": None,
                "alertAggregation": None,
            },
        }
        self.mqtt_system_cmd = None
        self.mqtt_buzzer_cmd = None
        self.mqtt_buzzer_mode_cmd = None
        self.mqtt_camera_alert_cmd = None
        self.mqtt_alerts_reset_cmd = None
        self.mqtt_fan_cmd = None
        self.mqtt_fan_mode_cmd = None
        self.mqtt_reed_cmd = None
        self.mqtt_reed_mode_cmd = None
        self.mqtt_shock_cmd = None
        self.mqtt_shock_mode_cmd = None
        self.mqtt_connected = False
        self.buzzer_silence_until = 0.0
        self.mqtt_client = None
        self.camera_alert_state = "NORMAL"

    def log_event(self, msg):
        ts = time.strftime("%H:%M:%S")
        print(f"\n[EVENT {ts}] {msg}")

    def mqtt_log(self, msg):
        ts = time.strftime("%H:%M:%S")
        print(f"\n[MQTT {ts}] {msg}")

    def on_mqtt_connect(self, client, userdata, flags, rc):
        if rc == 0:
            self.mqtt_connected = True
            client.subscribe(self.config.mqtt_sub_topic)
            self.mqtt_log("Connected and subscribed")
        else:
            self.mqtt_log(f"Connect failed rc={rc}")

    def on_mqtt_disconnect(self, client, userdata, rc):
        self.mqtt_connected = False
        if rc != 0:
            self.mqtt_log("Disconnected, will retry")

    def on_mqtt_message(self, client, userdata, msg):
        try:
            raw = msg.payload.decode().strip()
        except Exception:
            return
        payload_upper = raw.upper()

        with self.state_lock:
            if msg.topic.endswith("/system"):
                if payload_upper in ("ON", "OFF"):
                    self.mqtt_system_cmd = payload_upper
                    self.mqtt_log(f"control/system <- {payload_upper}")
            elif msg.topic.endswith("/buzzer"):
                if payload_upper in ("ON", "OFF", "SILENCE"):
                    self.mqtt_buzzer_cmd = payload_upper
                    self.mqtt_log(f"control/buzzer <- {payload_upper}")
            elif msg.topic.endswith("/buzzer/mode"):
                if payload_upper in ("AUTO", "MANUAL"):
                    self.mqtt_buzzer_mode_cmd = payload_upper
                    self.mqtt_log(f"control/buzzer/mode <- {payload_upper}")
            elif msg.topic.endswith("/camera_alert"):
                if payload_upper in ("NORMAL", "WARNING_LOW", "WARNING_HIGH", "CRITICAL_LOW", "CRITICAL_HIGH"):
                    self.mqtt_camera_alert_cmd = payload_upper
                    self.mqtt_log(f"control/camera_alert <- {payload_upper}")
            elif msg.topic.endswith("/alerts_reset"):
                try:
                    payload = json.loads(raw)
                except Exception:
                    payload = None
                metrics = []
                if isinstance(payload, dict):
                    metrics = payload.get("metrics") or []
                if isinstance(metrics, list):
                    cleaned = []
                    for item in metrics:
                        if isinstance(item, str):
                            cleaned.append(item)
                    if cleaned:
                        self.mqtt_alerts_reset_cmd = cleaned
                        self.mqtt_log(f"control/alerts_reset <- {cleaned}")
            elif msg.topic.endswith("/fan/mode"):
                if payload_upper in ("AUTO", "MANUAL"):
                    self.mqtt_fan_mode_cmd = payload_upper
                    self.mqtt_log(f"control/fan/mode <- {payload_upper}")
            elif msg.topic.endswith("/fan"):
                if payload_upper in ("ON", "OFF"):
                    self.mqtt_fan_cmd = payload_upper
                    self.mqtt_log(f"control/fan <- {payload_upper}")
            elif msg.topic.endswith("/reed/mode"):
                if payload_upper in ("AUTO", "MANUAL"):
                    self.mqtt_reed_mode_cmd = payload_upper
                    self.mqtt_log(f"control/reed/mode <- {payload_upper}")
            elif msg.topic.endswith("/reed"):
                if payload_upper in ("ON", "OFF"):
                    self.mqtt_reed_cmd = payload_upper
                    self.mqtt_log(f"control/reed <- {payload_upper}")
            elif msg.topic.endswith("/shock/mode"):
                if payload_upper in ("AUTO", "MANUAL"):
                    self.mqtt_shock_mode_cmd = payload_upper
                    self.mqtt_log(f"control/shock/mode <- {payload_upper}")
            elif msg.topic.endswith("/shock"):
                if payload_upper in ("ON", "OFF"):
                    self.mqtt_shock_cmd = payload_upper
                    self.mqtt_log(f"control/shock <- {payload_upper}")
            elif msg.topic.endswith("/thresholds"):
                try:
                    payload = json.loads(raw)
                    current = self.state.get("thresholds")
                    cleaned = self.normalize_thresholds(payload, current)
                except Exception:
                    cleaned = None
                if cleaned is not None:
                    reset_metrics = self._compute_threshold_resets(self.state.get("thresholds"), cleaned)
                    self.state["thresholds"] = cleaned
                    if reset_metrics:
                        self.pending_reset_metrics.update(reset_metrics)
                    self.mqtt_log(f"control/thresholds <- {cleaned}")
                else:
                    self.mqtt_log("control/thresholds <- invalid payload")

    def setup_mqtt(self):
        client = mqtt.Client(client_id=self.config.mqtt_client_id)
        if self.config.mqtt_user:
            client.username_pw_set(self.config.mqtt_user, self.config.mqtt_pass or "")
        client.on_connect = self.on_mqtt_connect
        client.on_disconnect = self.on_mqtt_disconnect
        client.on_message = self.on_mqtt_message
        client.reconnect_delay_set(min_delay=1, max_delay=10)
        client.connect(self.config.mqtt_host, self.config.mqtt_port, keepalive=60)
        client.loop_start()
        self.mqtt_client = client

    def stop_mqtt(self):
        if self.mqtt_client is None:
            return
        try:
            self.mqtt_client.loop_stop()
        except Exception:
            pass
        try:
            self.mqtt_client.disconnect()
        except Exception:
            pass

    def set_system_state(self, desired_on, source):
        with self.state_lock:
            current = self.state["system_on"]
            if current == desired_on:
                return
            self.state["system_on"] = desired_on
            if not desired_on:
                self.state["reed_active"] = False
                self.state["reed_manual_active"] = False
                self.state["last_shock_time"] = 0.0
                self.state["shock_manual_active"] = False
                self.state["buzzer_mode"] = "OFF"
                self.state["buzzer_manual_on"] = False
                self.state["fan_on"] = False
                self.state["rgb_mode"] = "RED"

        if desired_on:
            with self.state_lock:
                if self.state["reed_mode"] == "AUTO":
                    self.state["reed_active"] = read_reed_active()
                self.state["rgb_mode"] = "GREEN"
            set_green()
            self.log_event(f"System ON ({source})")
        else:
            buzzer_off()
            set_red()
            fan_off()
            self.log_event(f"System OFF ({source})")

    def reed_callback(self, channel):
        with self.state_lock:
            if not self.state["system_on"]:
                return
            if self.state["reed_mode"] != "AUTO":
                return
            self.state["reed_active"] = read_reed_active()

    def shock_callback(self, channel):
        with self.state_lock:
            if not self.state["system_on"]:
                return
            if self.state["shock_mode"] != "AUTO":
                return
            self.state["last_shock_time"] = time.time()

    def button_callback(self, channel):
        with self.state_lock:
            desired_on = not self.state["system_on"]
        self.set_system_state(desired_on, "button")

    def setup_gpio(self):
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BCM)

        setup_reed(callback=self.reed_callback, bounce_ms=self.config.reed_bounce_ms)
        setup_shock(callback=self.shock_callback, bounce_ms=self.config.shock_bounce_ms)
        setup_button(callback=self.button_callback, bounce_ms=self.config.button_bounce_ms)

        setup_buzzer()
        setup_rgb()
        setup_fan()

        with self.state_lock:
            self.state["reed_active"] = read_reed_active()
            self.state["fan_on"] = False

    def cleanup_gpio(self):
        try:
            buzzer_off()
            rgb_off()
            fan_off()
        except Exception:
            pass
        cleanup_reed()
        cleanup_shock()
        cleanup_button()
        cleanup_buzzer()
        cleanup_rgb()
        cleanup_fan()
        GPIO.cleanup()

    def esp32_thread(self):
        init_serial(port=ESP32_PORT, baud=ESP32_BAUD)
        while not self.stop_event.is_set():
            with self.state_lock:
                system_on = self.state["system_on"]
            if not system_on:
                close_serial()
                time.sleep(0.2)
                continue
            try:
                result = read_values()
            except Exception as e:
                self.log_event(f"ESP32 serial error: {e}")
                close_serial()
                time.sleep(1)
                continue
            if result:
                temp_c, water_pct = result
                with self.state_lock:
                    self.state["esp32_temp_c"] = temp_c
                    self.state["esp32_water_pct"] = water_pct
                    self.state["esp32_last_update"] = time.time()
            else:
                time.sleep(0.01)

    def bme_thread(self):
        init_bme(address=DEFAULT_I2C_ADDRESS, bus=DEFAULT_I2C_BUS)
        while not self.stop_event.is_set():
            with self.state_lock:
                system_on = self.state["system_on"]
            if not system_on:
                close_bme()
                time.sleep(0.2)
                continue
            try:
                temp_c, hum, pres = read_bme(address=DEFAULT_I2C_ADDRESS)
                with self.state_lock:
                    self.state["bme_temp_c"] = temp_c
                    self.state["bme_humidity"] = hum
                    self.state["bme_pressure"] = pres
            except Exception as e:
                self.log_event(f"BME280 read error: {e}")
                close_bme()
                time.sleep(1)
            time.sleep(1)

    def buzzer_thread(self):
        while not self.stop_event.is_set():
            with self.state_lock:
                mode = self.state["buzzer_mode"]
                system_on = self.state["system_on"]
            if not system_on or mode == "OFF":
                buzzer_off()
                time.sleep(0.1)
                continue
            if mode == "CONTINUOUS":
                buzzer_on()
                time.sleep(0.1)
                continue
            if mode == "BEEP_BEEP":
                for on_time, off_time in [(0.12, 0.12), (0.12, 0.12), (0.12, 0.55)]:
                    if self.stop_event.is_set():
                        break
                    with self.state_lock:
                        if self.state["buzzer_mode"] != "BEEP_BEEP" or not self.state["system_on"]:
                            break
                    buzzer_on()
                    time.sleep(on_time)
                    buzzer_off()
                    time.sleep(off_time)
            else:
                buzzer_off()
                time.sleep(0.1)

    def rgb_thread(self):
        blink_on = False
        while not self.stop_event.is_set():
            with self.state_lock:
                mode = self.state["rgb_mode"]
            if mode == "BLINK_RED":
                blink_on = not blink_on
                if blink_on:
                    set_red()
                else:
                    rgb_off()
                time.sleep(0.3)
                continue
            if mode == "BLINK_BLUE":
                blink_on = not blink_on
                if blink_on:
                    set_blue()
                else:
                    rgb_off()
                time.sleep(0.3)
                continue
            if mode == "GREEN":
                set_green()
            elif mode == "RED":
                set_red()
            else:
                rgb_off()
            time.sleep(0.2)

    def format_value(self, val, fmt):
        if val is None:
            return "N/A"
        return fmt.format(val)

    def _coerce_number(self, val):
        if isinstance(val, (int, float)):
            return float(val)
        if isinstance(val, str):
            try:
                return float(val.strip())
            except ValueError:
                return None
        return None

    def normalize_thresholds(self, payload, current=None):
        if not isinstance(payload, dict):
            return None

        def pick(*keys):
            for key in keys:
                if key in payload:
                    return payload[key]
            return None

        min_level = self._coerce_number(pick("minWaterLevelPct"))
        max_level = self._coerce_number(pick("maxWaterLevelPct"))
        max_water_temp = self._coerce_number(pick("maxWaterTempC", "waterTempMaxC"))
        max_ambient_temp = self._coerce_number(pick("maxAmbientTempC", "ambientTempMaxC"))
        has_alert_mild = "alertMildMin" in payload
        has_alert_critical = "alertCriticalMin" in payload
        has_alert_method = "alertAggregation" in payload
        alert_mild = self._coerce_number(pick("alertMildMin"))
        alert_critical = self._coerce_number(pick("alertCriticalMin"))
        alert_method = pick("alertAggregation")

        if isinstance(current, dict):
            if min_level is None:
                min_level = self._coerce_number(current.get("minWaterLevelPct"))
            if max_level is None:
                max_level = self._coerce_number(current.get("maxWaterLevelPct"))
            if max_water_temp is None:
                max_water_temp = self._coerce_number(current.get("maxWaterTempC"))
            if max_ambient_temp is None:
                max_ambient_temp = self._coerce_number(current.get("maxAmbientTempC"))

        if None in (min_level, max_level, max_water_temp, max_ambient_temp):
            return None
        if not (0 <= min_level <= 100 and 0 <= max_level <= 100):
            return None
        if min_level >= max_level:
            return None
        if not (0 <= max_water_temp <= 60):
            return None
        if not (0 <= max_ambient_temp <= 60):
            return None

        cleaned = {
            "minWaterLevelPct": float(min_level),
            "maxWaterLevelPct": float(max_level),
            "maxWaterTempC": float(max_water_temp),
            "maxAmbientTempC": float(max_ambient_temp),
        }
        if not has_alert_mild and alert_mild is None and isinstance(current, dict):
            alert_mild = current.get("alertMildMin")
        if not has_alert_critical and alert_critical is None and isinstance(current, dict):
            alert_critical = current.get("alertCriticalMin")
        if not has_alert_method and alert_method is None and isinstance(current, dict):
            alert_method = current.get("alertAggregation")

        if alert_mild is not None:
            cleaned["alertMildMin"] = float(alert_mild)
        if alert_critical is not None:
            cleaned["alertCriticalMin"] = float(alert_critical)
        if isinstance(alert_method, str) and alert_method.lower() in ("mean", "median"):
            cleaned["alertAggregation"] = alert_method.lower()
        return cleaned

    def _compute_threshold_resets(self, prev, current):
        if not isinstance(current, dict):
            return set()
        if not isinstance(prev, dict):
            return {"waterTemp", "ambientTemp", "waterLevel"}

        reset = set()
        if prev.get("maxWaterTempC") != current.get("maxWaterTempC"):
            reset.add("waterTemp")
        if prev.get("maxAmbientTempC") != current.get("maxAmbientTempC"):
            reset.add("ambientTemp")
        if (
            prev.get("minWaterLevelPct") != current.get("minWaterLevelPct")
            or prev.get("maxWaterLevelPct") != current.get("maxWaterLevelPct")
        ):
            reset.add("waterLevel")

        if (
            prev.get("alertMildMin") != current.get("alertMildMin")
            or prev.get("alertCriticalMin") != current.get("alertCriticalMin")
            or prev.get("alertAggregation") != current.get("alertAggregation")
        ):
            return {"waterTemp", "ambientTemp", "waterLevel"}
        return reset

    def evaluate_thresholds(self, esp_temp, esp_water, ambient_temp, thresholds):
        if not isinstance(thresholds, dict):
            return False, []

        min_level = thresholds.get("minWaterLevelPct")
        max_level = thresholds.get("maxWaterLevelPct")
        max_water_temp = thresholds.get("maxWaterTempC")
        max_ambient_temp = thresholds.get("maxAmbientTempC")

        reasons = []
        if esp_water is not None:
            if min_level is not None and esp_water < min_level:
                reasons.append("water_level_low")
            if max_level is not None and esp_water > max_level:
                reasons.append("water_level_high")
        if esp_temp is not None and max_water_temp is not None and esp_temp > max_water_temp:
            reasons.append("water_temp_high")
        if ambient_temp is not None and max_ambient_temp is not None and ambient_temp > max_ambient_temp:
            reasons.append("ambient_temp_high")

        return bool(reasons), reasons

    def water_temp_exceeded(self, esp_temp, thresholds):
        if not isinstance(thresholds, dict):
            return False
        max_water_temp = thresholds.get("maxWaterTempC")
        if esp_temp is None or max_water_temp is None:
            return False
        return esp_temp > max_water_temp

    def _aggregate(self, values, method):
        filtered = [v for v in values if isinstance(v, (int, float))]
        if not filtered:
            return None
        if method == "median":
            sorted_vals = sorted(filtered)
            mid = len(sorted_vals) // 2
            if len(sorted_vals) % 2 == 0:
                return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
            return sorted_vals[mid]
        return sum(filtered) / len(filtered)

    def _update_history(self, now, esp_temp, esp_water, ambient_temp, mild_min, critical_min):
        max_window = max(mild_min, critical_min, 1)
        cutoff = now - (max_window * 60)
        self.sample_history.append(
            {"ts": now, "esp_temp": esp_temp, "water_pct": esp_water, "ambient_temp": ambient_temp}
        )
        while self.sample_history and self.sample_history[0]["ts"] < cutoff:
            self.sample_history.popleft()

    def _aggregate_window(self, key, window_min, method, since_ts=None):
        cutoff = time.time() - (window_min * 60)
        if isinstance(since_ts, (int, float)):
            cutoff = max(cutoff, float(since_ts))
        values = [item.get(key) for item in self.sample_history if item["ts"] >= cutoff]
        return self._aggregate(values, method)

    def _evaluate_alert_state(self, thresholds):
        method = thresholds.get("alertAggregation")
        mild_min = thresholds.get("alertMildMin")
        critical_min = thresholds.get("alertCriticalMin")
        if not method or not mild_min or not critical_min:
            for key in self.metric_breach_start:
                self.metric_breach_start[key] = None
            return "NORMAL"
        mild_min = float(mild_min)
        critical_min = float(critical_min)
        if not self.sample_history:
            return "NORMAL"
        min_level = thresholds.get("minWaterLevelPct")
        max_level = thresholds.get("maxWaterLevelPct")
        max_water_temp = thresholds.get("maxWaterTempC")
        max_ambient_temp = thresholds.get("maxAmbientTempC")

        now = time.time()

        def eval_metric(metric_key, sample_key, min_value=None, max_value=None):
            reset_ts = self.metric_reset_ts.get(metric_key, 0.0)
            mild_val = self._aggregate_window(sample_key, mild_min, method, reset_ts)
            critical_val = self._aggregate_window(sample_key, critical_min, method, reset_ts)

            mild_breach = False
            critical_breach = False
            if isinstance(min_value, (int, float)) and mild_val is not None and mild_val < min_value:
                mild_breach = True
            if isinstance(max_value, (int, float)) and mild_val is not None and mild_val > max_value:
                mild_breach = True
            if isinstance(min_value, (int, float)) and critical_val is not None and critical_val < min_value:
                critical_breach = True
            if isinstance(max_value, (int, float)) and critical_val is not None and critical_val > max_value:
                critical_breach = True

            if not mild_breach:
                self.metric_breach_start[metric_key] = None
                return "NORMAL"
            if self.metric_breach_start[metric_key] is None:
                self.metric_breach_start[metric_key] = now
                return "NORMAL"
            elapsed = now - self.metric_breach_start[metric_key]
            if elapsed >= critical_min * 60 and critical_breach:
                return "CRITICAL"
            if elapsed >= mild_min * 60 and mild_breach:
                return "WARNING"
            return "NORMAL"

        water_state = eval_metric("waterLevel", "water_pct", min_level, max_level)
        water_temp_state = (
            "NORMAL"
            if not isinstance(max_water_temp, (int, float))
            else eval_metric("waterTemp", "esp_temp", None, max_water_temp)
        )
        ambient_state = (
            "NORMAL"
            if not isinstance(max_ambient_temp, (int, float))
            else eval_metric("ambientTemp", "ambient_temp", None, max_ambient_temp)
        )

        if "CRITICAL" in (water_state, water_temp_state, ambient_state):
            return "CRITICAL"
        if "WARNING" in (water_state, water_temp_state, ambient_state):
            return "WARNING"
        return "NORMAL"

    def apply_mqtt_commands(self, system_on, now):
        with self.state_lock:
            sys_cmd = self.mqtt_system_cmd
            buz_cmd = self.mqtt_buzzer_cmd
            buz_mode_cmd = self.mqtt_buzzer_mode_cmd
            reset_cmd = self.mqtt_alerts_reset_cmd
            fan_cmd = self.mqtt_fan_cmd
            fan_mode_cmd = self.mqtt_fan_mode_cmd
            reed_cmd = self.mqtt_reed_cmd
            reed_mode_cmd = self.mqtt_reed_mode_cmd
            shock_cmd = self.mqtt_shock_cmd
            shock_mode_cmd = self.mqtt_shock_mode_cmd

        if not system_on:
            if sys_cmd == "ON":
                self.set_system_state(True, "MQTT")
                with self.state_lock:
                    self.mqtt_system_cmd = None
            elif sys_cmd == "OFF":
                with self.state_lock:
                    self.mqtt_system_cmd = None
            with self.state_lock:
                self.mqtt_buzzer_cmd = None
                self.mqtt_buzzer_mode_cmd = None
                self.mqtt_camera_alert_cmd = None
                self.mqtt_alerts_reset_cmd = None
                self.mqtt_fan_cmd = None
                self.mqtt_fan_mode_cmd = None
                self.mqtt_reed_cmd = None
                self.mqtt_reed_mode_cmd = None
                self.mqtt_shock_cmd = None
                self.mqtt_shock_mode_cmd = None
            self.buzzer_silence_until = 0.0
            return

        if sys_cmd == "OFF":
            self.set_system_state(False, "MQTT")
            with self.state_lock:
                self.mqtt_system_cmd = None
        elif sys_cmd == "ON":
            self.set_system_state(True, "MQTT")
            with self.state_lock:
                self.mqtt_system_cmd = None

        if buz_mode_cmd in ("AUTO", "MANUAL"):
            with self.state_lock:
                self.state["buzzer_control_mode"] = buz_mode_cmd
                if buz_mode_cmd == "AUTO":
                    self.state["buzzer_manual_on"] = False
                self.mqtt_buzzer_mode_cmd = None

        if self.mqtt_camera_alert_cmd is not None:
            with self.state_lock:
                self.camera_alert_state = self.mqtt_camera_alert_cmd
                self.mqtt_camera_alert_cmd = None

        if reset_cmd:
            self.pending_reset_metrics.update(reset_cmd)
            with self.state_lock:
                self.mqtt_alerts_reset_cmd = None

        if fan_mode_cmd in ("AUTO", "MANUAL"):
            with self.state_lock:
                self.state["fan_mode"] = fan_mode_cmd
                self.mqtt_fan_mode_cmd = None

        if fan_cmd in ("ON", "OFF"):
            with self.state_lock:
                fan_mode = self.state["fan_mode"]
            if fan_mode == "MANUAL":
                if fan_cmd == "ON":
                    fan_on()
                    with self.state_lock:
                        self.state["fan_on"] = True
                        self.mqtt_fan_cmd = None
                elif fan_cmd == "OFF":
                    fan_off()
                    with self.state_lock:
                        self.state["fan_on"] = False
                        self.mqtt_fan_cmd = None
            else:
                with self.state_lock:
                    self.mqtt_fan_cmd = None

        if reed_mode_cmd in ("AUTO", "MANUAL"):
            with self.state_lock:
                self.state["reed_mode"] = reed_mode_cmd
                if reed_mode_cmd == "AUTO":
                    self.state["reed_active"] = read_reed_active()
                    self.state["reed_manual_active"] = False
                self.mqtt_reed_mode_cmd = None

        if reed_cmd in ("ON", "OFF"):
            with self.state_lock:
                reed_mode = self.state["reed_mode"]
            if reed_mode == "MANUAL":
                with self.state_lock:
                    self.state["reed_manual_active"] = reed_cmd == "ON"
                    self.state["reed_active"] = self.state["reed_manual_active"]
                    self.mqtt_reed_cmd = None
            else:
                with self.state_lock:
                    self.mqtt_reed_cmd = None

        if shock_mode_cmd in ("AUTO", "MANUAL"):
            with self.state_lock:
                self.state["shock_mode"] = shock_mode_cmd
                if shock_mode_cmd == "AUTO":
                    self.state["shock_manual_active"] = False
                    self.state["last_shock_time"] = 0.0
                self.mqtt_shock_mode_cmd = None

        if shock_cmd in ("ON", "OFF"):
            with self.state_lock:
                shock_mode = self.state["shock_mode"]
            if shock_mode == "MANUAL":
                with self.state_lock:
                    self.state["shock_manual_active"] = shock_cmd == "ON"
                    self.mqtt_shock_cmd = None
            else:
                with self.state_lock:
                    self.mqtt_shock_cmd = None

        if buz_cmd is not None:
            with self.state_lock:
                buzzer_mode = self.state["buzzer_control_mode"]
            if buzzer_mode == "MANUAL":
                if buz_cmd in ("ON", "OFF"):
                    with self.state_lock:
                        self.state["buzzer_manual_on"] = buz_cmd == "ON"
                        self.mqtt_buzzer_cmd = None
            else:
                if buz_cmd in ("SILENCE", "OFF"):
                    self.buzzer_silence_until = now + 10.0
                with self.state_lock:
                    self.mqtt_buzzer_cmd = None

    def main_loop(self):
        while not self.stop_event.is_set():
            now = time.time()
            with self.state_lock:
                system_on = self.state["system_on"]
                esp_temp = self.state["esp32_temp_c"]
                esp_water = self.state["esp32_water_pct"]
                esp_last = self.state["esp32_last_update"]
                bme_temp = self.state["bme_temp_c"]
                bme_hum = self.state["bme_humidity"]
                bme_pres = self.state["bme_pressure"]
                reed_active = self.state["reed_active"]
                reed_mode = self.state["reed_mode"]
                last_shock_time = self.state["last_shock_time"]
                fan_state = self.state["fan_on"]
                fan_mode = self.state["fan_mode"]
                shock_mode = self.state["shock_mode"]
                shock_manual_active = self.state["shock_manual_active"]
                current_mode = self.state["buzzer_mode"]
                current_rgb = self.state["rgb_mode"]
                buzzer_control_mode = self.state["buzzer_control_mode"]
                buzzer_manual_on = self.state["buzzer_manual_on"]
                thresholds = self.state["thresholds"]

            self.apply_mqtt_commands(system_on, now)

            with self.state_lock:
                fan_state = self.state["fan_on"]
                fan_mode = self.state["fan_mode"]
                thresholds = self.state["thresholds"]
                camera_alert_state = self.camera_alert_state

            if not system_on:
                shock_active = False
            elif shock_mode == "MANUAL":
                shock_active = bool(shock_manual_active)
            else:
                shock_active = (now - last_shock_time) <= self.config.shock_active_window
            silence_active = now < self.buzzer_silence_until
            if self.pending_reset_metrics:
                reset_now = now
                for metric in self.pending_reset_metrics:
                    if metric in self.metric_reset_ts:
                        self.metric_reset_ts[metric] = reset_now
                    if metric in self.metric_breach_start:
                        self.metric_breach_start[metric] = None
                self.pending_reset_metrics.clear()

            mild_min = None
            critical_min = None
            if isinstance(thresholds, dict):
                mild_min = thresholds.get("alertMildMin")
                critical_min = thresholds.get("alertCriticalMin")

            if system_on and mild_min and critical_min:
                self._update_history(now, esp_temp, esp_water, bme_temp, float(mild_min), float(critical_min))

            alert_state = self._evaluate_alert_state(thresholds) if isinstance(thresholds, dict) else "NORMAL"
            threshold_alert = alert_state in ("WARNING", "CRITICAL")
            threshold_reasons = []

            if system_on and fan_mode == "AUTO":
                desired_fan_on = alert_state == "CRITICAL"
                if desired_fan_on != fan_state:
                    if desired_fan_on:
                        fan_on()
                    else:
                        fan_off()
                    self.state["fan_on"] = desired_fan_on

            if not system_on:
                desired_mode = "OFF"
            elif camera_alert_state.startswith("CRITICAL"):
                desired_mode = "BEEP_BEEP"
            elif buzzer_control_mode == "MANUAL":
                desired_mode = "CONTINUOUS" if buzzer_manual_on else "OFF"
            elif alert_state == "CRITICAL":
                desired_mode = "BEEP_BEEP"
            elif silence_active:
                desired_mode = "OFF"
            elif reed_active:
                desired_mode = "CONTINUOUS"
            elif shock_active:
                desired_mode = "BEEP_BEEP"
            else:
                desired_mode = "OFF"

            if desired_mode != current_mode:
                with self.state_lock:
                    self.state["buzzer_mode"] = desired_mode
                if desired_mode == "CONTINUOUS":
                    if reed_active:
                        self.log_event("Reed triggered -> buzzer continuous")
                    elif buzzer_control_mode == "MANUAL" and buzzer_manual_on:
                        self.log_event("MQTT buzzer MANUAL -> buzzer continuous")
                elif desired_mode == "BEEP_BEEP":
                    if alert_state == "CRITICAL":
                        self.log_event("Critical alert -> buzzer beep_beep")
                    else:
                        self.log_event("Shock triggered -> buzzer beep_beep")
                else:
                    if system_on:
                        if silence_active:
                            self.log_event("MQTT buzzer silence -> buzzer off")
                        else:
                            self.log_event("No alerts -> buzzer off")
                    else:
                        self.log_event("System OFF -> buzzer off")
                current_mode = desired_mode

            if not system_on:
                desired_rgb = "RED"
            elif alert_state == "CRITICAL":
                desired_rgb = "BLINK_RED"
            elif camera_alert_state.startswith("CRITICAL"):
                desired_rgb = "BLINK_BLUE"
            elif reed_active and shock_active:
                desired_rgb = "BLINK_RED"
            else:
                desired_rgb = "GREEN"

            if desired_rgb != current_rgb:
                with self.state_lock:
                    self.state["rgb_mode"] = desired_rgb
                current_rgb = desired_rgb

            status_line = (
                f"system_on={system_on} | "
                f"esp32 temp_c={self.format_value(esp_temp, '{:.2f}')} "
                f"water_pct={self.format_value(esp_water, '{}')} | "
                f"bme280 temp_c={self.format_value(bme_temp, '{:.2f}')} "
                f"hum={self.format_value(bme_hum, '{:.2f}')} "
                f"pres={self.format_value(bme_pres, '{:.2f}')} | "
                f"reed={reed_active} shock={shock_active} | "
                f"buzzer_state={current_mode} | fan_state={'ON' if fan_state else 'OFF'}"
            )

            print("\r" + status_line.ljust(160), end="", flush=True)

            snapshot = {
                "ts": int(now),
                "system_on": system_on,
                "esp32": {
                    "waterTempC": esp_temp,
                    "waterLevelPct": esp_water,
                    "lastUpdate": int(esp_last) if esp_last else None,
                },
                "bme280": {
                    "ambientTempC": bme_temp,
                    "humidityPct": bme_hum,
                    "pressureHpa": bme_pres,
                },
                "safety": {
                    "reed": reed_active,
                    "shock": shock_active,
                },
                "outputs": {
                    "buzzer_state": current_mode,
                    "fan_on": fan_state,
                    "rgb": current_rgb,
                },
                "modes": {
                    "fan": fan_mode,
                    "reed": reed_mode,
                    "shock": shock_mode,
                    "buzzer": buzzer_control_mode,
                },
            "thresholds": thresholds,
            "alerts": {
                "threshold_exceeded": threshold_alert,
                "reasons": threshold_reasons,
                "state": alert_state,
            },
        }

            if self.mqtt_client is not None:
                try:
                    self.mqtt_client.publish(
                        self.config.mqtt_pub_topic,
                        json.dumps(snapshot),
                        qos=0,
                        retain=False,
                    )
                except Exception:
                    pass

            time.sleep(1)

    def run(self):
        self.setup_gpio()
        set_green()

        self.setup_mqtt()

        threads = [
            threading.Thread(target=self.esp32_thread, daemon=True),
            threading.Thread(target=self.bme_thread, daemon=True),
            threading.Thread(target=self.buzzer_thread, daemon=True),
            threading.Thread(target=self.rgb_thread, daemon=True),
        ]

        for t in threads:
            t.start()

        try:
            self.main_loop()
        except KeyboardInterrupt:
            pass
        finally:
            self.stop_event.set()
            for t in threads:
                t.join(timeout=1.0)
            self.stop_mqtt()
            close_serial()
            close_bme()
            self.cleanup_gpio()
            print("\n[INFO] Shutdown complete")
