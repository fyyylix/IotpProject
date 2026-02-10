#!/usr/bin/env python3
"""
Test script for shock/vibration sensor (GPIO24, interrupt-driven).
Uses edge detection interrupts to capture vibration events in real-time.
Verify sensor detects vibrations/shocks when triggered, interrupt handler responds immediately, and no false positives occur.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
GPIO_PIN = 24
shock_count = 0
last_shock_time = 0

def setup_gpio():
    """Initialize GPIO for shock/vibration sensor."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_PIN, GPIO.IN)
    print(f"[OK] GPIO{GPIO_PIN} configured as INPUT")

def cleanup_gpio():
    """Clean up GPIO resources."""
    try:
        GPIO.remove_event_detect(GPIO_PIN)
        GPIO.cleanup()
        print("[INFO] GPIO cleanup completed")
    except:
        pass

def shock_callback(channel):
    """Callback function triggered on vibration/shock detection."""
    global shock_count, last_shock_time
    
    current_time = time.time()
    time_since_last = current_time - last_shock_time
    shock_count += 1
    
    print(f"[SHOCK] Vibration detected! (Event #{shock_count}) - Time since last: {time_since_last:.3f}s")
    last_shock_time = current_time

def main():
    global last_shock_time
    
    print("[INFO] Shock/Vibration Sensor Test (GPIO24)")
    print("[INFO] Detecting vibrations via interrupt. Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        # Set up interrupt on rising edge
        GPIO.add_event_detect(GPIO_PIN, GPIO.RISING, callback=shock_callback, bouncetime=50)
        print("[OK] Interrupt handler attached to GPIO24 (bouncetime=50ms)")
        print("[INFO] Shake or tap the sensor to trigger events...")
        print("-" * 50)
        
        last_shock_time = time.time()
        start_time = time.time()
        
        # Keep script running to process interrupts
        while True:
            elapsed_time = time.time() - start_time
            
            # Print summary every 10 seconds
            if int(elapsed_time) % 10 == 0 and int(elapsed_time) != int(elapsed_time - 0.1):
                print(f"[INFO] Running for {int(elapsed_time)}s - Total shocks detected: {shock_count}")
            
            time.sleep(0.1)
    
    except KeyboardInterrupt:
        total_time = time.time() - start_time
        print(f"\n[INFO] Test interrupted by user.")
        print(f"[STATS] Total runtime: {total_time:.1f}s | Total shocks detected: {shock_count}")
        cleanup_gpio()
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_gpio()
        sys.exit(1)

if __name__ == "__main__":
    main()
