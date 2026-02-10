#!/usr/bin/env python3
"""
RGB LED helper (GPIO16=Red, GPIO20=Green, GPIO21=Blue).
"""

import time
import RPi.GPIO as GPIO

RED_PIN = 16
GREEN_PIN = 20
BLUE_PIN = 21


def setup_rgb():
    GPIO.setup(RED_PIN, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(GREEN_PIN, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(BLUE_PIN, GPIO.OUT, initial=GPIO.LOW)


def set_rgb(red_on, green_on, blue_on):
    GPIO.output(RED_PIN, GPIO.HIGH if red_on else GPIO.LOW)
    GPIO.output(GREEN_PIN, GPIO.HIGH if green_on else GPIO.LOW)
    GPIO.output(BLUE_PIN, GPIO.HIGH if blue_on else GPIO.LOW)


def set_red():
    set_rgb(True, False, False)


def set_green():
    set_rgb(False, True, False)


def set_blue():
    set_rgb(False, False, True)


def rgb_off():
    set_rgb(False, False, False)


def cleanup_rgb():
    try:
        rgb_off()
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    setup_rgb()
    print("[INFO] RGB test: red 1s, green 1s, off 1s. Ctrl+C to exit.")
    try:
        while True:
            set_red()
            time.sleep(1)
            set_green()
            time.sleep(1)
            rgb_off()
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_rgb()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
