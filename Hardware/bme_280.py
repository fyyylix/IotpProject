#!/usr/bin/env python3
"""
BME280 sensor helper (I2C bus 1 by default).
"""

DEFAULT_I2C_ADDRESS = 0x76
DEFAULT_I2C_BUS = 1

_bus = None
_calib = None
_bme280 = None


def init_bme(address=DEFAULT_I2C_ADDRESS, bus=DEFAULT_I2C_BUS):
    global _bus, _calib, _bme280
    if _bus is not None:
        return
    import smbus2
    import bme280
    _bme280 = bme280
    _bus = smbus2.SMBus(bus)
    _calib = bme280.load_calibration_params(_bus, address)


def read_bme(address=DEFAULT_I2C_ADDRESS):
    if _bus is None:
        init_bme(address=address)
    data = _bme280.sample(_bus, address, _calib)
    return data.temperature, data.humidity, data.pressure


def close_bme():
    global _bus, _calib
    if _bus is None:
        return
    try:
        _bus.close()
    except Exception:
        pass
    _bus = None
    _calib = None


def main():
    print("[INFO] Reading BME280 every 2 seconds. Ctrl+C to exit.")
    try:
        while True:
            temp_c, hum, pres = read_bme()
            print(f"Temp: {temp_c:.2f} C | Humidity: {hum:.2f}% | Pressure: {pres:.2f} hPa")
            time.sleep(2)
    except KeyboardInterrupt:
        pass
    finally:
        close_bme()


if __name__ == "__main__":
    import time
    main()
