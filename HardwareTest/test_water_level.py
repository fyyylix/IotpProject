#!/usr/bin/env python3
"""
Test script for HW-038 water level sensor (analog output via MCP3008 ADC).
Reads analog voltage from sensor to measure actual water level (0-100%).
Verify sensor can measure varying water levels and ADC conversion works correctly.
NOTE: Requires MCP3008 ADC connected via SPI (CE0, default channel 0).
"""

import time
import sys

try:
    import spidev
except ImportError:
    print("[ERROR] Required library not found. Install with:")
    print("  sudo pip3 install spidev")
    sys.exit(1)

# SPI and ADC setup
SPI_BUS = 0
SPI_DEVICE = 0  # CE0
ADC_CHANNEL = 0  # MCP3008 channel connected to HW-038 analog output

def read_adc(channel, spi):
    """Read analog value from MCP3008 ADC.
    
    Args:
        channel: ADC channel (0-7)
        spi: SPI device object
    
    Returns:
        int: ADC value (0-1023 for 10-bit resolution)
    """
    if channel < 0 or channel > 7:
        return -1
    
    # MCP3008 communication protocol
    adc = spi.xfer2([1, (8 + channel) << 4, 0])
    data = ((adc[1] & 3) << 8) + adc[2]
    return data

def get_water_level_percentage(adc_value, min_val=0, max_val=1023):
    """Convert ADC reading to water level percentage.
    
    Args:
        adc_value: Raw ADC reading (0-1023)
        min_val: Minimum ADC value (sensor in air)
        max_val: Maximum ADC value (sensor fully submerged)
    
    Returns:
        float: Water level percentage (0-100%)
    """
    # Clamp value to valid range
    adc_value = max(min_val, min(adc_value, max_val))
    
    # Convert to percentage
    percentage = ((adc_value - min_val) / (max_val - min_val)) * 100
    return percentage

def setup_spi():
    """Initialize SPI for MCP3008 ADC communication."""
    try:
        spi = spidev.SpiDev()
        spi.open(SPI_BUS, SPI_DEVICE)
        spi.max_speed_hz = 1350000  # 1.35 MHz
        print(f"[OK] SPI initialized (Bus={SPI_BUS}, Device={SPI_DEVICE}, Channel={ADC_CHANNEL})")
        return spi
    except Exception as e:
        print(f"[ERROR] Failed to initialize SPI: {e}")
        print("[HINT] Enable SPI via: sudo raspi-config -> Interface Options -> SPI")
        return None

def cleanup_spi(spi):
    """Clean up SPI resources."""
    try:
        if spi:
            spi.close()
        print("[INFO] SPI cleanup completed")
    except:
        pass

def main():
    print("[INFO] HW-038 Water Level Sensor Test (Analog Measurement)")
    print(f"[INFO] Reading analog values via MCP3008 ADC (Channel {ADC_CHANNEL})")
    print("[INFO] Measuring water level every 1 second. Press Ctrl+C to exit.")
    print("-" * 50)
    
    spi = setup_spi()
    if not spi:
        sys.exit(1)
    
    try:
        time.sleep(0.5)
        
        # Calibration values (adjust based on your sensor)
        MIN_ADC = 0      # ADC value when sensor is dry/in air
        MAX_ADC = 1023   # ADC value when fully submerged
        
        print("[INFO] Sensor calibration (adjust MIN_ADC/MAX_ADC in code if needed):")
        print(f"        MIN (dry): {MIN_ADC} | MAX (wet): {MAX_ADC}")
        print("-" * 50)
        
        # Take initial readings for baseline
        print("[INFO] Taking 5 baseline readings...")
        baseline_sum = 0
        for i in range(5):
            value = read_adc(ADC_CHANNEL, spi)
            baseline_sum += value
            print(f"        Reading {i+1}: {value}")
            time.sleep(0.2)
        
        baseline_avg = baseline_sum / 5
        print(f"[OK] Baseline average (dry sensor): {baseline_avg:.1f}")
        print("-" * 50)
        
        previous_level = None
        
        while True:
            # Read ADC value
            adc_value = read_adc(ADC_CHANNEL, spi)
            
            # Convert to voltage (assuming 3.3V reference)
            voltage = (adc_value / 1023.0) * 3.3
            
            # Calculate water level percentage
            water_level = get_water_level_percentage(adc_value, MIN_ADC, MAX_ADC)
            
            # Create visual bar
            bar_length = 20
            filled = int((water_level / 100) * bar_length)
            bar = '█' * filled + '░' * (bar_length - filled)
            
            # Determine status
            if water_level < 10:
                status = "DRY"
            elif water_level < 30:
                status = "LOW"
            elif water_level < 70:
                status = "MEDIUM"
            else:
                status = "HIGH"
            
            # Display reading
            print(f"[{status:^6}] ADC: {adc_value:4d} | {voltage:.2f}V | Level: {water_level:5.1f}% [{bar}]")
            
            # Alert on significant change
            if previous_level is not None:
                change = abs(water_level - previous_level)
                if change > 10:
                    print(f"         └─> Change detected: {change:+.1f}%")
            
            previous_level = water_level
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n[INFO] Test interrupted by user. Exiting gracefully.")
        cleanup_spi(spi)
        sys.exit(0)
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
        cleanup_spi(spi)
        sys.exit(1)

if __name__ == "__main__":
    main()
