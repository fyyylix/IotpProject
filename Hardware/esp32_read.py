#!/usr/bin/env python3
import re
import time

PORT = "/dev/ttyUSB0"
BAUD = 115200
TIMEOUT = 1

PATTERN = re.compile(r"Temperature:\s*([-0-9.]+)\s*C\s*\|\s*Water Level:\s*([0-9]+)\s*%")

_ser = None


def parse_line(line):
    m = PATTERN.search(line)
    if not m:
        return None
    try:
        temp_c = float(m.group(1))
        water_pct = int(m.group(2))
    except ValueError:
        return None
    return temp_c, water_pct


def init_serial(port=PORT, baud=BAUD, timeout=TIMEOUT):
    global _ser
    if _ser is not None:
        return
    import serial
    _ser = serial.Serial(port, baud, timeout=timeout)


def close_serial():
    global _ser
    if _ser is None:
        return
    try:
        _ser.close()
    except Exception:
        pass
    _ser = None


def read_values():
    if _ser is None:
        init_serial()
    line = _ser.readline().decode(errors="ignore").strip()
    if not line:
        return None
    return parse_line(line)


def main():
    init_serial()
    print(f"Reading from {PORT} @ {BAUD}...")
    try:
        while True:
            result = read_values()
            if result:
                temp_c, water_pct = result
                print(f"temp_c={temp_c:.2f}, water_pct={water_pct}")
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        close_serial()


if __name__ == "__main__":
    main()
