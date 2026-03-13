"""Sensor simulator for PLC Fire Detection System.

This script simulates sensor readings (temperature, smoke level, flame) and writes them to a shared file or prints them.

In a real system, this would publish to PLC I/O, a message bus, or serial interface.
"""

import json
import random
import time

OUTPUT_FILE = "sensor_data.json"


def generate_sensor_reading():
    return {
        "temperature_c": round(random.uniform(20.0, 120.0), 1),
        "smoke_ppm": round(random.uniform(0.0, 500.0), 1),
        "flame_detected": random.choice([False, False, False, True]),
        "timestamp": time.time(),
    }


def write_reading(reading):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(reading, f, indent=2)


def main():
    print("Starting sensor simulator (press Ctrl+C to stop)")
    try:
        while True:
            reading = generate_sensor_reading()
            write_reading(reading)
            print(f"Wrote sensor reading: {reading}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("Sensor simulator stopped.")


if __name__ == "__main__":
    main()
