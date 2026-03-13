# PLC Fire Detection System

A simple demonstration project that simulates fire detection sensors, PLC logic, and a SCADA-like dashboard for monitoring.

## Project Structure

- `sensor_simulator.py` - Simulates sensor inputs (temperature, smoke, flame) and publishes them for PLC logic to consume.
- `plc_logic.py` - Contains PLC-like logic that decides when to trigger alarms and mitigation based on sensor readings.
- `scada_dashboard.py` - A simple dashboard to monitor system state and alarm conditions.

## Getting Started

1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\\Scripts\\activate  # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the simulator + PLC logic (example):
   ```bash
   python sensor_simulator.py
   python plc_logic.py
   python scada_dashboard.py
   ```

## License

This project is licensed under the MIT License. See `LICENSE`.
