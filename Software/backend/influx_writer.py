import json
import logging
import queue
import threading
import time
from datetime import datetime, timezone

from influxdb_client import InfluxDBClient, Point, WritePrecision

from config import INFLUX_BUCKET, INFLUX_ORG, INFLUX_TOKEN, INFLUX_URL, QUEUE_MAX

logger = logging.getLogger("flask-backend")


def flatten_snapshot(snapshot, parent_key=""):
    flat = {}
    ignored = []
    for key, value in snapshot.items():
        new_key = f"{parent_key}_{key}" if parent_key else key
        if isinstance(value, dict):
            nested, nested_ignored = flatten_snapshot(value, new_key)
            flat.update(nested)
            ignored.extend(nested_ignored)
        elif isinstance(value, (int, float, bool)):
            flat[new_key] = value
        else:
            ignored.append(new_key)
    return flat, ignored


class InfluxWriter:
    def __init__(self, state):
        self.state = state
        self.queue = queue.Queue(maxsize=QUEUE_MAX)
        self.stop_event = threading.Event()
        self.thread = None
        self.client = None

    def start(self):
        if not INFLUX_TOKEN:
            logger.warning("INFLUX_TOKEN missing, Influx writes disabled.")
            self.state.set_influx_connected(False)
            return
        self.client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
        self.thread = threading.Thread(target=self._worker, daemon=True)
        self.thread.start()

    def stop(self):
        self.stop_event.set()
        if self.thread:
            self.thread.join(timeout=3)
        if self.client:
            try:
                self.client.close()
            except Exception:
                pass

    def enqueue(self, snapshot, received_ts):
        item = {"snapshot": snapshot, "ts": received_ts}
        if self.queue.full():
            try:
                self.queue.get_nowait()
                logger.warning("Influx queue full, dropping oldest snapshot")
            except queue.Empty:
                pass
        try:
            self.queue.put_nowait(item)
        except queue.Full:
            logger.warning("Influx queue full, dropping new snapshot")

    def _worker(self):
        try:
            ready = self.client.ping()
            self.state.set_influx_connected(bool(ready))
            logger.info("InfluxDB connected: %s", bool(ready))
        except Exception as exc:
            logger.error("InfluxDB ping failed: %s", exc)
            self.state.set_influx_connected(False)

        write_api = self.client.write_api()
        ignored_logged = set()

        while not self.stop_event.is_set():
            try:
                item = self.queue.get(timeout=0.5)
            except queue.Empty:
                continue

            snapshot = item["snapshot"]
            ts = item["ts"]
            flat_fields, ignored_keys = flatten_snapshot(snapshot)

            for ignored_key in ignored_keys:
                if ignored_key not in ignored_logged:
                    logger.warning("Ignoring non-numeric field: %s", ignored_key)
                    ignored_logged.add(ignored_key)

            point = Point("sensor_snapshot").time(
                datetime.fromtimestamp(ts, tz=timezone.utc), WritePrecision.NS
            )

            device_id = snapshot.get("deviceId")
            location = snapshot.get("location")
            if isinstance(device_id, str):
                point = point.tag("deviceId", device_id)
            if isinstance(location, str):
                point = point.tag("location", location)

            for key, value in flat_fields.items():
                try:
                    point = point.field(key, value)
                except Exception:
                    logger.warning("Failed to add field: %s", key)

            raw_json = json.dumps(snapshot)
            if len(raw_json.encode("utf-8")) <= 20 * 1024:
                point = point.field("raw", raw_json)

            try:
                write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
            except Exception as exc:
                logger.error("Influx write failed: %s", exc)

        try:
            write_api.flush()
        except Exception:
            pass
