import serial
import time
import csv

# Connect to Arduino
arduino = serial.Serial(port="COM10", baudrate=9600, timeout=1)
time.sleep(2)

# Create CSV file to log data
with open("vitals_log.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Time", "HeartRate", "SpO2", "SystolicBP", "DiastolicBP"])

    while True:
        if arduino.in_waiting > 0:
            data = arduino.readline().decode("utf-8").strip()
            if data:
                try:
                    # Example: "HR:75,SpO2:97,BP:118/78"
                    parts = data.split(",")
                    hr = int(parts[0].split(":")[1])
                    spo2 = int(parts[1].split(":")[1])
                    bp_parts = parts[2].split(":")[1].split("/")
                    systolic = int(bp_parts[0])
                    diastolic = int(bp_parts[1])

                    # Print nicely
                    print(f"HR: {hr} bpm | SpO₂: {spo2}% | BP: {systolic}/{diastolic} mmHg")

                    # Log to CSV
                    writer.writerow([time.strftime("%H:%M:%S"), hr, spo2, systolic, diastolic])
                    file.flush()

                except Exception as e:
                    print("Parsing error:", e)
