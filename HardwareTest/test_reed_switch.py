#!/usr/bin/env python3
"""
Test script for mini reed switch (GPIO22, passive, internal pull-up).
Uses interrupt-driven edge detection to capture magnetic field changes.
Verify reed switch can detect magnet proximity with minimal latency and interrupts trigger reliably.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
GPIO_PIN = 22

def setup_gpio():
    """Initialize GPIO for reed switch with internal pull-up."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    print(f"[OK] GPIO{GPIO_PIN} configured as INPUT with internal pull-up")

def cleanup_gpio():
    """Clean up GPIO resources."""
    try:
        GPIO.remove_event_detect(GPIO_PIN)
        GPIO.cleanup()
        print("[INFO] GPIO cleanup completed")
    except:
        pass

def reed_callback(channel):
    """Callback function triggered on rising/falling edge."""
    state = GPIO.input(channel)
    if state == GPIO.LOW:
        print(f"[ALERT] Magnet detected! GPIO{channel} = LOW (closed)")
    else:
        print(f"[OK] Magnet not detected. GPIO{channel} = HIGH (open)")

def main():
    print("[INFO] Mini Reed Switch Test (GPIO22)")
    print("[INFO] Detecting magnet proximity via interrupt. Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        # Set up interrupt on both rising and falling edges
        GPIO.add_event_detect(GPIO_PIN, GPIO.BOTH, callback=reed_callback, bouncetime=20)
        print("[OK] Interrupt handler attached to GPIO22 (bouncetime=20ms)")
        print("[INFO] Bring magnet near reed switch to test...")
        print("-" * 50)
        
        # Keep script running to process interrupts
        while True:
            time.sleep(0.1)
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        cleanup_gpio()
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_gpio()
        sys.exit(1)

if __name__ == "__main__":
    main()
