#!/usr/bin/env python3
"""
Test script for push button (GPIO25, internal pull-up, interrupt-driven).
Uses edge detection interrupts to capture button press and release events.
Verify button press/release detected reliably, debouncing works correctly, and no spurious triggers occur.
"""

import RPi.GPIO as GPIO
import time
import sys

# GPIO setup
GPIO_PIN = 25
button_press_count = 0
button_release_count = 0

def setup_gpio():
    """Initialize GPIO for push button with internal pull-up."""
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

def button_callback(channel):
    """Callback function triggered on button press/release."""
    global button_press_count, button_release_count
    
    state = GPIO.input(channel)
    
    if state == GPIO.LOW:
        button_press_count += 1
        print(f"[BUTTON] Button PRESSED (Press #{button_press_count})")
    else:
        button_release_count += 1
        print(f"[BUTTON] Button RELEASED (Release #{button_release_count})")

def main():
    print("[INFO] Push Button Test (GPIO25)")
    print("[INFO] Detecting button press/release via interrupt.")
    print("[INFO] Press button multiple times. Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        setup_gpio()
        time.sleep(0.5)
        
        # Set up interrupt on both rising and falling edges (press and release)
        GPIO.add_event_detect(GPIO_PIN, GPIO.BOTH, callback=button_callback, bouncetime=20)
        print("[OK] Interrupt handler attached to GPIO25 (bouncetime=20ms)")
        print("[INFO] Waiting for button events...")
        print("-" * 50)
        
        start_time = time.time()
        
        # Keep script running to process interrupts
        while True:
            elapsed_time = time.time() - start_time
            
            # Print summary every 10 seconds
            if int(elapsed_time) % 10 == 0 and int(elapsed_time) != int(elapsed_time - 0.1):
                total_presses = button_press_count + button_release_count
                print(f"[INFO] Running for {int(elapsed_time)}s - Presses: {button_press_count} | Releases: {button_release_count}")
            
            time.sleep(0.1)
    
    except KeyboardInterrupt:
        total_time = time.time() - start_time
        total_presses = button_press_count + button_release_count
        print(f"\n[INFO] Test interrupted by user.")
        print(f"[STATS] Total runtime: {total_time:.1f}s | Presses: {button_press_count} | Releases: {button_release_count}")
        cleanup_gpio()
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_gpio()
        sys.exit(1)

if __name__ == "__main__":
    main()
