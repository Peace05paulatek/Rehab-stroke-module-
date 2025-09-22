import serial
import time
import csv
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import pyttsx3  # for voice alerts

# ----------------- SETUP -----------------
# Arduino COM port (update if needed)
arduino = serial.Serial(port="COM10", baudrate=9600, timeout=1)
time.sleep(2)

# CSV setup
file = open("vitals_log.csv", "w", newline="")
writer = csv.writer(file)
writer.writerow(["Time", "HeartRate", "SpO2", "BP_sys", "BP_dia", "Temp", "Resp", "ECG", "EMG", "GyroX", "GyroY", "GyroZ"])

# Data storage
times, hr, spo2, bp_sys, bp_dia, temp, resp, ecg, emg, gx, gy, gz = ([] for _ in range(12))
start_time = time.time()

# Voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 160)   # speed of speech
engine.setProperty('volume', 1.0) # max volume

def speak_alert(message):
    engine.say(message)
    engine.runAndWait()

# ----------------- LIVE PLOT -----------------
fig, axs = plt.subplots(4, 2, figsize=(12, 8))
axs = axs.ravel()

def animate(i):
    global start_time
    if arduino.in_waiting > 0:
        line = arduino.readline().decode('utf-8').strip()
        data = line.split(",")

        if len(data) == 11:
            t = time.time() - start_time
            try:
                h, s, bps, bpd, tp, r, e, m, x, y, z = map(float, data)

                # Append values
                times.append(t); hr.append(h); spo2.append(s); bp_sys.append(bps)
                bp_dia.append(bpd); temp.append(tp); resp.append(r)
                ecg.append(e); emg.append(m); gx.append(x); gy.append(y); gz.append(z)

                writer.writerow([t, h, s, bps, bpd, tp, r, e, m, x, y, z])

                # ----------------- ALERT LOGIC -----------------
                if h > 110:  # high HR
                    speak_alert("Warning. Heart rate too high.")
                if h < 55:   # low HR
                    speak_alert("Warning. Heart rate too low.")
                if s < 93:   # low SpO2
                    speak_alert("Oxygen saturation is low. Alert medical personnel.")
                if bps > 140 or bpd > 95:
                    speak_alert("Blood pressure is high.")
                if tp > 38.0:
                    speak_alert("Warning. Patient temperature is above normal.")
                if r < 10 or r > 22:
                    speak_alert("Abnormal respiration rate detected.")

                # ----------------- PLOTTING -----------------
                axs[0].cla(); axs[0].plot(times, hr, 'r'); axs[0].set_title("Heart Rate")
                axs[1].cla(); axs[1].plot(times, spo2, 'b'); axs[1].set_title("SpO₂")
                axs[2].cla(); axs[2].plot(times, bp_sys, 'g', label="Sys"); axs[2].plot(times, bp_dia, 'm', label="Dia"); axs[2].legend(); axs[2].set_title("Blood Pressure")
                axs[3].cla(); axs[3].plot(times, temp, 'c'); axs[3].set_title("Temperature")
                axs[4].cla(); axs[4].plot(times, resp, 'y'); axs[4].set_title("Respiration Rate")
                axs[5].cla(); axs[5].plot(times, ecg, 'k'); axs[5].set_title("ECG Waveform")
                axs[6].cla(); axs[6].plot(times, emg, 'orange'); axs[6].set_title("EMG Activity")
                axs[7].cla(); axs[7].plot(times, gx, label="X"); axs[7].plot(times, gy, label="Y"); axs[7].plot(times, gz, label="Z"); axs[7].legend(); axs[7].set_title("Gyroscope")

                plt.tight_layout()

            except:
                pass

ani = FuncAnimation(fig, animate, interval=1000)
plt.show()
