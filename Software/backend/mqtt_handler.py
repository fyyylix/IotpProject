import json
import logging
import time

import paho.mqtt.client as mqtt

from config import MQTT_CLIENT_ID, MQTT_HOST, MQTT_PASS, MQTT_PORT, MQTT_USER, SNAPSHOT_TOPIC

logger = logging.getLogger("flask-backend")


class MqttHandler:
    def __init__(self, state, influx_writer, topics):
        self.state = state
        self.influx_writer = influx_writer
        self.topics = topics
        self.client = mqtt.Client(client_id=MQTT_CLIENT_ID, clean_session=True)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        if MQTT_USER:
            self.client.username_pw_set(MQTT_USER, MQTT_PASS)
        self.loop_started = False

    def start(self):
        self.client.connect_async(MQTT_HOST, MQTT_PORT, keepalive=60)
        if not self.loop_started:
            self.client.loop_start()
            self.loop_started = True

    def stop(self):
        try:
            if self.loop_started:
                self.client.loop_stop()
            self.client.disconnect()
        except Exception:
            pass

    def publish(self, topic, payload):
        if not self.client.is_connected():
            logger.error("MQTT publish failed (not connected): %s", topic)
            return False
        res = self.client.publish(topic, payload)
        if res.rc != mqtt.MQTT_ERR_SUCCESS:
            logger.error("MQTT publish error (%s): %s", res.rc, topic)
            return False
        return True

    def _on_connect(self, client, userdata, flags, rc):
        connected = rc == 0
        self.state.set_mqtt_connected(connected)
        if connected:
            logger.info("MQTT connected")
            res, _ = client.subscribe(SNAPSHOT_TOPIC)
            if res != mqtt.MQTT_ERR_SUCCESS:
                logger.error("MQTT subscribe failed: %s", res)
        else:
            logger.error("MQTT connect failed: %s", rc)

    def _on_disconnect(self, client, userdata, rc):
        self.state.set_mqtt_connected(False)
        if rc != 0:
            logger.warning("MQTT disconnected unexpectedly: %s", rc)
        else:
            logger.info("MQTT disconnected")

    def _on_message(self, client, userdata, msg):
        try:
            payload = msg.payload.decode("utf-8")
            snapshot = json.loads(payload)
            if not isinstance(snapshot, dict):
                raise ValueError("Snapshot is not a JSON object")
        except Exception as exc:
            logger.error("Invalid snapshot payload: %s", exc)
            return

        received_ts = time.time()
        self.state.update_snapshot(snapshot, received_ts)
        self.influx_writer.enqueue(snapshot, received_ts)
