"""Simple SCADA-like dashboard for fire detection system.

Reads the latest sensor and PLC status from JSON files and prints a dashboard view.
"""

import json
import time

SENSOR_FILE = "sensor_data.json"


def read_json_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def render_dashboard(sensor_data):
    print("\n=== SCADA DASHBOARD ===")
    if not sensor_data:
        print("No data available.")
        return

    print(f"Temperature: {sensor_data.get('temperature_c', 'N/A')} °C")
    print(f"Smoke Level: {sensor_data.get('smoke_ppm', 'N/A')} ppm")
    print(f"Flame: {sensor_data.get('flame_detected', 'N/A')}")
    print(f"Timestamp: {sensor_data.get('timestamp', 'N/A')}")


def main():
    print("Starting SCADA dashboard (press Ctrl+C to stop)")
    try:
        while True:
            sensor_data = read_json_file(SENSOR_FILE)
            render_dashboard(sensor_data)
            time.sleep(2)
    except KeyboardInterrupt:
        print("SCADA dashboard stopped.")


if __name__ == "__main__":
    main()
