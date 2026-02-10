#!/usr/bin/env python3
"""
Test script for relay controlling DC fan (GPIO18, externally powered).
Cycles fan ON/OFF to test relay switching and fan operation.
Verify relay switches correctly and DC fan responds to ON/OFF commands.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
GPIO_PIN = 18

def setup_gpio():
    """Initialize GPIO for relay control."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_PIN, GPIO.OUT, initial=GPIO.LOW)
    print(f"[OK] GPIO{GPIO_PIN} configured as OUTPUT")

def cleanup_gpio():
    """Clean up GPIO resources."""
    try:
        GPIO.output(GPIO_PIN, GPIO.LOW)
        GPIO.cleanup()
        print("[INFO] GPIO cleanup completed (relay disabled)")
    except:
        pass

def main():
    print("[INFO] DC Fan Relay Control Test")
    print(f"[INFO] Testing relay ON/OFF on GPIO{GPIO_PIN}")
    print("[INFO] Fan is externally powered. Test will cycle fan ON and OFF.")
    print("[INFO] Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        print("[OK] GPIO initialized, fan OFF")
        print("-" * 50)
        
        # Test fan ON/OFF cycles
        print("\n[TEST] Running 5 ON/OFF cycles (3 seconds ON, 2 seconds OFF):")
        for i in range(5):
            # Turn fan ON
            GPIO.output(GPIO_PIN, GPIO.HIGH)
            print(f"[ON] Cycle {i+1}/5 - Fan ON (relay activated)")
            time.sleep(3)
            
            # Turn fan OFF
            GPIO.output(GPIO_PIN, GPIO.LOW)
            print(f"[OFF] Cycle {i+1}/5 - Fan OFF (relay deactivated)")
            time.sleep(2)
        
        print("\n[INFO] ON/OFF cycling completed. Test successful.")
        print("[INFO] Running continuous ON test for 10 seconds...")
        
        GPIO.output(GPIO_PIN, GPIO.HIGH)
        for i in range(10):
            print(f"[ON] Fan running continuously... ({i+1}/10s)")
            time.sleep(1)
        
        GPIO.output(GPIO_PIN, GPIO.LOW)
        print("[OFF] Fan stopped. Test completed successfully.")
    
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
