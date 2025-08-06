import serial
from datetime import datetime
from serial.tools import list_ports

# --- Configuration ---
SERIAL_PORT = 'COM4'
BAUD_RATE   = 115200

print("Available ports:", [p.device for p in list_ports.comports()])

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"Opened serial port {SERIAL_PORT} at {BAUD_RATE} baud.")
except serial.SerialException as e:
    print(f"Error opening {SERIAL_PORT}: {e}")
    exit(1)

def log_to_file(sensor_name, data_items):
    ts       = datetime.now().strftime('%Y%m%d%H%M%S')
    filename = f"{sensor_name}.csv"
    line     = ts + "," + ",".join(data_items) + "\n"
    with open(filename, 'a') as f:
        f.write(line)

try:
    while True:
        raw = ser.readline().decode('utf-8', errors='ignore').strip()
        if not raw:
            continue

        # 1) show the raw line
        print("RAW >", raw)

        parts  = raw.split(',')
        sensor = parts[0]
        values = parts[1:]

        # 2) optionally show parsed fields
        print("PARSED >", sensor, values)

        if sensor in ('DHT22', 'HC-SR04', 'LSM6DS3'):
            log_to_file(sensor, values)

except KeyboardInterrupt:
    print("\nData collection stopped by user.")

finally:
    ser.close()
    print("Serial port closed.")
