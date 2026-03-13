"""PLC logic for fire detection.

Reads sensor data from `sensor_data.json` and decides whether to raise an alarm.
"""

import json
import time

INPUT_FILE = "sensor_data.json"

# Thresholds (tunable)
TEMPERATURE_THRESHOLD = 80.0  # Celsius
SMOKE_THRESHOLD = 200.0  # PPM


def read_sensor_data():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        return None


def evaluate_fire_condition(reading):
    if reading is None:
        return None

    temperature = reading.get("temperature_c")
    smoke = reading.get("smoke_ppm")
    flame = reading.get("flame_detected")

    alarm = False
    reasons = []

    if temperature is not None and temperature >= TEMPERATURE_THRESHOLD:
        alarm = True
        reasons.append(f"High temperature ({temperature}°C >= {TEMPERATURE_THRESHOLD}°C)")

    if smoke is not None and smoke >= SMOKE_THRESHOLD:
        alarm = True
        reasons.append(f"High smoke ({smoke} ppm >= {SMOKE_THRESHOLD} ppm)")

    if flame:
        alarm = True
        reasons.append("Flame detected")

    return {"alarm": alarm, "reasons": reasons, "reading": reading}


def main():
    print("Starting PLC logic (press Ctrl+C to stop)")
    try:
        while True:
            reading = read_sensor_data()
            result = evaluate_fire_condition(reading)
            if result is None:
                print("No sensor data available yet.")
            else:
                if result["alarm"]:
                    print("*** ALARM: Fire condition detected! ***")
                    for reason in result["reasons"]:
                        print(f" - {reason}")
                else:
                    print("System normal.")
            time.sleep(2)
    except KeyboardInterrupt:
        print("PLC logic stopped.")


if __name__ == "__main__":
    main()
