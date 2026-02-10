#!/usr/bin/env python3
"""
Test script for DS18B20 1-Wire temperature sensor (GPIO4).
Reads temperature via the w1_slave interface (/sys/bus/w1/devices/).
Verify that the sensor is correctly wired and the 1-Wire bus recognizes the device.
"""

import time
import glob
import sys

def read_temp_raw():
    """Read raw temperature data from DS18B20 via 1-Wire interface."""
    try:
        device_file = glob.glob("/sys/bus/w1/devices/28-*/w1_slave")[0]
    except IndexError:
        print("[ERROR] DS18B20 device not found. Check wiring and 1-Wire module is loaded.")
        return None
    
    try:
        with open(device_file, 'r') as f:
            lines = f.readlines()
        return lines
    except Exception as e:
        print(f"[ERROR] Failed to read temperature: {e}")
        return None

def read_temp():
    """Parse temperature from raw sensor data."""
    lines = read_temp_raw()
    if lines is None:
        return None
    
    if lines[0].strip()[-3:] != 'YES':
        print("[WARNING] CRC check failed, reading invalid")
        return None
    
    try:
        pos = lines[1].find('t=')
        if pos != -1:
            temp_raw = int(lines[1][pos+2:])
            temp_c = temp_raw / 1000.0
            temp_f = (temp_c * 9/5) + 32
            return temp_c, temp_f
    except Exception as e:
        print(f"[ERROR] Failed to parse temperature: {e}")
    
    return None

def main():
    print("[INFO] DS18B20 Temperature Sensor Test")
    print("[INFO] Reading temperature every 2 seconds. Press Ctrl+C to exit.")
    print("-" * 50)
    
    try:
        while True:
            result = read_temp()
            if result:
                temp_c, temp_f = result
                print(f"[OK] Temperature: {temp_c:.2f}°C ({temp_f:.2f}°F)")
            else:
                print("[FAIL] Unable to read temperature")
            
            time.sleep(2)
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
