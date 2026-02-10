#!/usr/bin/env python3
import argparse
import os

from controller import ControllerConfig, HardwareController


def build_config():
    parser = argparse.ArgumentParser(description="Aquaponics hardware controller")
    parser.add_argument("--mqtt-host", default=os.getenv("MQTT_HOST", "localhost"))
    parser.add_argument("--mqtt-port", type=int, default=int(os.getenv("MQTT_PORT", "1883")))
    parser.add_argument("--mqtt-client-id", default=os.getenv("MQTT_CLIENT_ID", "raspi-hardware"))
    parser.add_argument("--mqtt-user", default=os.getenv("MQTT_USER", "pi-controller"))
    parser.add_argument("--mqtt-pass", default=os.getenv("MQTT_PASS", "1234"))
    parser.add_argument("--mqtt-pub-topic", default="aquaponics/sensors/snapshot")
    parser.add_argument("--mqtt-sub-topic", default="aquaponics/control/#")
    parser.add_argument("--button-bounce-ms", type=int, default=200)
    parser.add_argument("--reed-bounce-ms", type=int, default=50)
    parser.add_argument("--shock-bounce-ms", type=int, default=50)
    parser.add_argument("--shock-active-window", type=float, default=1.0)
    args = parser.parse_args()

    return ControllerConfig(
        mqtt_host=args.mqtt_host,
        mqtt_port=args.mqtt_port,
        mqtt_client_id=args.mqtt_client_id,
        mqtt_user=args.mqtt_user,
        mqtt_pass=args.mqtt_pass,
        mqtt_pub_topic=args.mqtt_pub_topic,
        mqtt_sub_topic=args.mqtt_sub_topic,
        button_bounce_ms=args.button_bounce_ms,
        reed_bounce_ms=args.reed_bounce_ms,
        shock_bounce_ms=args.shock_bounce_ms,
        shock_active_window=args.shock_active_window,
    )


def main():
    config = build_config()
    controller = HardwareController(config)
    controller.run()


if __name__ == "__main__":
    main()
