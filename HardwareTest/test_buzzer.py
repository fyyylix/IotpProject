#!/usr/bin/env python3
"""
Test script for active buzzer (binary ON/OFF, GPIO23).
Tests buzzer activation and deactivation in timed intervals.
Verify buzzer sounds when GPIO23=HIGH and remains silent when GPIO23=LOW, no tone generation needed.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
GPIO_PIN = 23

def setup_gpio():
    """Initialize GPIO for active buzzer."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_PIN, GPIO.OUT, initial=GPIO.LOW)
    print(f"[OK] GPIO{GPIO_PIN} configured as OUTPUT (initially LOW)")

def cleanup_gpio():
    """Clean up GPIO resources."""
    try:
        GPIO.output(GPIO_PIN, GPIO.LOW)
        GPIO.cleanup()
        print("[INFO] GPIO cleanup completed (buzzer disabled)")
    except:
        pass

def beep(duration=0.5, count=1, interval=0.2):
    """Generate beep(s) on active buzzer.
    
    Args:
        duration: Length of each beep in seconds
        count: Number of beeps
        interval: Time between beeps in seconds
    """
    for i in range(count):
        GPIO.output(GPIO_PIN, GPIO.HIGH)
        print(f"[BEEP] Buzzer ON")
        time.sleep(duration)
        
        GPIO.output(GPIO_PIN, GPIO.LOW)
        print(f"[BEEP] Buzzer OFF")
        
        if i < count - 1:
            time.sleep(interval)

def main():
    print("[INFO] Active Buzzer Test (GPIO23)")
    print("[INFO] Testing buzzer activation and deactivation patterns.")
    print("[INFO] Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        print("\n[TEST] Single beep (1 second):")
        beep(duration=1.0, count=1)
        time.sleep(1)
        
        print("\n[TEST] Three short beeps (0.2s each):")
        beep(duration=0.2, count=3, interval=0.3)
        time.sleep(1)
        
        print("\n[TEST] Continuous activation for 2 seconds:")
        GPIO.output(GPIO_PIN, GPIO.HIGH)
        print("[BEEP] Buzzer ON (continuous)")
        time.sleep(2)
        GPIO.output(GPIO_PIN, GPIO.LOW)
        print("[BEEP] Buzzer OFF")
        time.sleep(1)
        
        print("\n[TEST] SOS pattern (3 short, 3 long, 3 short):")
        # 3 short beeps
        beep(duration=0.2, count=3, interval=0.2)
        time.sleep(0.5)
        
        # 3 long beeps
        beep(duration=0.6, count=3, interval=0.2)
        time.sleep(0.5)
        
        # 3 short beeps
        beep(duration=0.2, count=3, interval=0.2)
        
        print("\n[OK] All buzzer tests completed successfully.")
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        GPIO.output(GPIO_PIN, GPIO.LOW)
        cleanup_gpio()
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_gpio()
        sys.exit(1)

if __name__ == "__main__":
    main()
