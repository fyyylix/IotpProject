#!/usr/bin/env python3
"""
Test script for BME280 I2C sensor (SDA GPIO2, SCL GPIO3).
Reads temperature, pressure, and humidity via I2C bus 1.
Verify I2C communication, sensor detection, and data retrieval accuracy.
"""

import time
import sys

try:
    import smbus2
    import bme280
except ImportError:
    print("[ERROR] Required library not found. Install with:")
    print("  sudo pip3 install smbus2 RPi.bme280")
    sys.exit(1)

# I2C bus address (default 0x76, sometimes 0x77)
# SDO pin determines address: SDO to GND = 0x76, SDO to VCC = 0x77
I2C_ADDRESS = 0x76
I2C_BUS = 1

def main():
    print("[INFO] BME280 I2C Sensor Test")
    print(f"[INFO] Scanning I2C bus {I2C_BUS}, address 0x{I2C_ADDRESS:02X}")
    print("[INFO] Reading sensor data every 2 seconds. Press Ctrl+C to exit.")
    print("-" * 50)
    print("[INFO] Wiring: SDA=GPIO2, SCL=GPIO3, VCC=3.3V, GND=GND")
    print("[INFO] CSB pin: Connect to VCC (3.3V) to enable I2C mode")
    print("[INFO] SDO pin determines I2C address (GND=0x76, VCC=0x77)")
    print("-" * 50)
    
    try:
        bus = smbus2.SMBus(I2C_BUS)
        
        # Load calibration parameters from sensor
        calibration_params = bme280.load_calibration_params(bus, I2C_ADDRESS)
        print("[OK] BME280 sensor initialized successfully")
        print("-" * 50)
        
        while True:
            try:
                # Take a single reading and return compensated_reading object
                data = bme280.sample(bus, I2C_ADDRESS, calibration_params)
                
                temp = data.temperature
                pressure = data.pressure
                humidity = data.humidity
                
                print(f"[OK] Temp: {temp:.2f}°C | Pressure: {pressure:.2f} hPa | Humidity: {humidity:.2f}%")
            
            except Exception as e:
                print(f"[ERROR] Failed to read sensor: {e}")
            
            time.sleep(2)
    
    except Exception as e:
        print(f"[FATAL] Failed to initialize sensor: {e}")
        print("[HINT] Check I2C wiring (SDA=GPIO2, SCL=GPIO3, 3.3V power)")
        print("[HINT] Verify sensor I2C address with: i2cdetect -y 1")
        print("[HINT] If address is 0x77, change I2C_ADDRESS in the code")
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        try:
            bus.close()
        except:
            pass
        sys.exit(0)

if __name__ == "__main__":
    main()
