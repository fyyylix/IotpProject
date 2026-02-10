import threading


class AppState:
    def __init__(self):
        self._snapshot = None
        self._snapshot_ts = None
        self._snapshot_lock = threading.Lock()
        self.mqtt_connected = False
        self.influx_connected = False

    def update_snapshot(self, snapshot, ts):
        with self._snapshot_lock:
            self._snapshot = snapshot
            self._snapshot_ts = ts

    def get_snapshot(self):
        with self._snapshot_lock:
            return self._snapshot, self._snapshot_ts

    def set_mqtt_connected(self, connected):
        self.mqtt_connected = connected

    def set_influx_connected(self, connected):
        self.influx_connected = connected

    def health(self):
        snapshot, ts = self.get_snapshot()
        return {
            "mqtt_connected": self.mqtt_connected,
            "influx_connected": self.influx_connected,
            "has_snapshot": snapshot is not None,
            "last_snapshot_ts": ts,
        }
