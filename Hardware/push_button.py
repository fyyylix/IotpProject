#!/usr/bin/env python3
"""
Push button helper (GPIO25, pull-up, falling edge).
"""

import time
import RPi.GPIO as GPIO

GPIO_PIN = 25


def setup_button(callback=None, bounce_ms=200):
    GPIO.setup(GPIO_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    if callback is not None:
        GPIO.add_event_detect(GPIO_PIN, GPIO.FALLING, callback=callback, bouncetime=bounce_ms)


def cleanup_button():
    try:
        GPIO.remove_event_detect(GPIO_PIN)
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    def on_press(channel):
        print("Button pressed")

    setup_button(on_press)
    print("[INFO] Press button. Ctrl+C to exit.")
    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_button()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
