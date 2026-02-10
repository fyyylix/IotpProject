#!/usr/bin/env python3
"""
Relay fan helper (GPIO18, active HIGH).
"""

import time
import RPi.GPIO as GPIO

GPIO_PIN = 18
_ACTIVE_HIGH = True


def setup_fan(active_high=True):
    global _ACTIVE_HIGH
    _ACTIVE_HIGH = active_high
    GPIO.setup(GPIO_PIN, GPIO.OUT, initial=GPIO.LOW if active_high else GPIO.HIGH)


def fan_on():
    GPIO.output(GPIO_PIN, GPIO.HIGH if _ACTIVE_HIGH else GPIO.LOW)


def fan_off():
    GPIO.output(GPIO_PIN, GPIO.LOW if _ACTIVE_HIGH else GPIO.HIGH)


def cleanup_fan():
    try:
        fan_off()
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    setup_fan()
    print("[INFO] Fan relay test: ON 2s, OFF 2s, repeat. Ctrl+C to exit.")
    try:
        while True:
            fan_on()
            time.sleep(2)
            fan_off()
            time.sleep(2)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_fan()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
