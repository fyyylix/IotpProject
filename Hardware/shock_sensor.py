#!/usr/bin/env python3
"""
Shock sensor helper (GPIO24, rising edge).
"""

import time
import RPi.GPIO as GPIO

GPIO_PIN = 24


def setup_shock(callback=None, bounce_ms=50):
    GPIO.setup(GPIO_PIN, GPIO.IN)
    if callback is not None:
        GPIO.add_event_detect(GPIO_PIN, GPIO.RISING, callback=callback, bouncetime=bounce_ms)


def cleanup_shock():
    try:
        GPIO.remove_event_detect(GPIO_PIN)
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    def on_shock(channel):
        print("Shock detected")

    setup_shock(on_shock)
    print("[INFO] Tap the sensor. Ctrl+C to exit.")
    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_shock()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
