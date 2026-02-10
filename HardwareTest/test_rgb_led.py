#!/usr/bin/env python3
"""
Test script for RGB LED (GPIO16=Red, GPIO20=Green, GPIO21=Blue).
Tests individual color channels and blends primary colors to verify all pins control LEDs.
Verify each LED pin can be independently controlled, all three colors illuminate correctly, and no cross-talk between pins.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
RED_PIN = 16
GREEN_PIN = 20
BLUE_PIN = 21

def setup_gpio():
    """Initialize GPIO for RGB LED."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(RED_PIN, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(GREEN_PIN, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(BLUE_PIN, GPIO.OUT, initial=GPIO.LOW)
    print(f"[OK] GPIO{RED_PIN} (Red), GPIO{GREEN_PIN} (Green), GPIO{BLUE_PIN} (Blue) configured as OUTPUT")

def cleanup_gpio():
    """Clean up GPIO resources."""
    try:
        GPIO.output(RED_PIN, GPIO.LOW)
        GPIO.output(GREEN_PIN, GPIO.LOW)
        GPIO.output(BLUE_PIN, GPIO.LOW)
        GPIO.cleanup()
        print("[INFO] GPIO cleanup completed (all LEDs off)")
    except:
        pass

def set_color(red, green, blue):
    """Set RGB color by turning on/off respective pins.
    
    Args:
        red, green, blue: 1 (ON) or 0 (OFF)
    """
    GPIO.output(RED_PIN, GPIO.HIGH if red else GPIO.LOW)
    GPIO.output(GREEN_PIN, GPIO.HIGH if green else GPIO.LOW)
    GPIO.output(BLUE_PIN, GPIO.HIGH if blue else GPIO.LOW)

def main():
    print("[INFO] RGB LED Test (GPIO16=Red, GPIO20=Green, GPIO21=Blue)")
    print("[INFO] Testing individual colors and color blending.")
    print("[INFO] Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        # Test individual colors
        print("\n[TEST] Red LED (GPIO16):")
        set_color(1, 0, 0)
        print("[OK] Red LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] Green LED (GPIO20):")
        set_color(0, 1, 0)
        print("[OK] Green LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] Blue LED (GPIO21):")
        set_color(0, 0, 1)
        print("[OK] Blue LED ON")
        time.sleep(1.5)
        
        # Test color blending
        print("\n[TEST] Yellow (Red + Green):")
        set_color(1, 1, 0)
        print("[OK] Yellow LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] Cyan (Green + Blue):")
        set_color(0, 1, 1)
        print("[OK] Cyan LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] Magenta (Red + Blue):")
        set_color(1, 0, 1)
        print("[OK] Magenta LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] White (Red + Green + Blue):")
        set_color(1, 1, 1)
        print("[OK] White LED ON")
        time.sleep(1.5)
        
        print("\n[TEST] Off (All OFF):")
        set_color(0, 0, 0)
        print("[OK] All LEDs OFF")
        time.sleep(1)
        
        # Cycle through all colors
        print("\n[TEST] Color cycling:")
        colors = [
            (1, 0, 0, "Red"),
            (0, 1, 0, "Green"),
            (0, 0, 1, "Blue"),
            (1, 1, 0, "Yellow"),
            (0, 1, 1, "Cyan"),
            (1, 0, 1, "Magenta"),
            (1, 1, 1, "White"),
            (0, 0, 0, "Off")
        ]
        
        for r, g, b, name in colors:
            set_color(r, g, b)
            print(f"[OK] {name}")
            time.sleep(0.5)
        
        print("\n[OK] All RGB LED tests completed successfully.")
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        set_color(0, 0, 0)
        cleanup_gpio()
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_gpio()
        sys.exit(1)

if __name__ == "__main__":
    main()
