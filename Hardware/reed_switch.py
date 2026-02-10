#!/usr/bin/env python3
"""
Reed switch helper (GPIO22, pull-up, both edges).
"""

import time
import RPi.GPIO as GPIO

GPIO_PIN = 22


def setup_reed(callback=None, bounce_ms=20):
    GPIO.setup(GPIO_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    if callback is not None:
        GPIO.add_event_detect(GPIO_PIN, GPIO.BOTH, callback=callback, bouncetime=bounce_ms)


def read_reed_active():
    return GPIO.input(GPIO_PIN) == GPIO.LOW


def cleanup_reed():
    try:
        GPIO.remove_event_detect(GPIO_PIN)
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    def on_change(channel):
        active = read_reed_active()
        print(f"Reed active={active}")

    setup_reed(on_change)
    print("[INFO] Move magnet near reed switch. Ctrl+C to exit.")
    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_reed()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
