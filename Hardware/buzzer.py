#!/usr/bin/env python3
"""
Active buzzer helper (GPIO23).
"""

import time
import RPi.GPIO as GPIO

GPIO_PIN = 23


def setup_buzzer():
    GPIO.setup(GPIO_PIN, GPIO.OUT, initial=GPIO.LOW)


def buzzer_on():
    GPIO.output(GPIO_PIN, GPIO.HIGH)


def buzzer_off():
    GPIO.output(GPIO_PIN, GPIO.LOW)


def cleanup_buzzer():
    try:
        GPIO.output(GPIO_PIN, GPIO.LOW)
    except Exception:
        pass


def main():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    setup_buzzer()
    print("[INFO] Buzzer test: ON 1s, OFF 1s, repeat. Ctrl+C to exit.")
    try:
        while True:
            buzzer_on()
            time.sleep(1)
            buzzer_off()
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_buzzer()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
