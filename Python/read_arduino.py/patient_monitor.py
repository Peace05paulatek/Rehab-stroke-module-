import serial
import time
import csv
import tkinter as tk
from tkinter import messagebox
import pyttsx3
import threading

# ================== Arduino Serial Connection ==================
try:
    arduino = serial.Serial(port="COM10", baudrate=9600, timeout=1)
    time.sleep(2)
    print("✅ Connected to Arduino")
except:
    arduino = None
    print("⚠️ Could not connect to Arduino. Running in demo mode.")

# ================== CSV Logging Setup ==================
csv_file = "vitals_log.csv"
with open(csv_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Time", "HeartRate", "SpO2", "BP_Systolic", "BP_Diastolic"])

# ================== Voice Engine ==================
engine = pyttsx3.init()
engine.setProperty("rate", 160)  # speaking speed

def speak(text):
    """Speak out text in a separate thread so GUI doesn’t freeze."""
    threading.Thread(target=lambda: engine.say(text) or engine.runAndWait(), daemon=True).start()

# ================== GUI Setup ==================
root = tk.Tk()
root.title("Stroke Rehab Robot - Vitals Monitor")
root.geometry("550x500")
root.config(bg="#f4f6f7")

# Patient name (for personalization)
PATIENT_NAME = "John"

label_title = tk.Label(root, text="Vitals Monitoring System", font=("Arial", 16, "bold"), bg="#f4f6f7")
label_title.pack(pady=10)

label_hr = tk.Label(root, text="Heart Rate: -- bpm", font=("Arial", 14), bg="#f4f6f7")
label_hr.pack(pady=5)

label_spo2 = tk.Label(root, text="SpO2: -- %", font=("Arial", 14), bg="#f4f6f7")
label_spo2.pack(pady=5)

label_bp = tk.Label(root, text="Blood Pressure: --/-- mmHg", font=("Arial", 14), bg="#f4f6f7")
label_bp.pack(pady=5)

label_exercise = tk.Label(root, text="Exercise: Waiting...", font=("Arial", 14, "italic"), fg="blue", bg="#f4f6f7")
label_exercise.pack(pady=20)

# ================== Buttons ==================
frame_buttons = tk.Frame(root, bg="#f4f6f7")
frame_buttons.pack(pady=10)

btn_start = tk.Button(frame_buttons, text="Start Exercise", font=("Arial", 12), bg="green", fg="white", width=15)
btn_start.grid(row=0, column=0, padx=10)

btn_stop = tk.Button(frame_buttons, text="Stop Exercise", font=("Arial", 12), bg="red", fg="white", width=15)
btn_stop.grid(row=0, column=1, padx=10)

btn_sos = tk.Button(root, text="🚨 SOS", font=("Arial", 14, "bold"), bg="orange", fg="white", width=20, height=2)
btn_sos.pack(pady=15)

# ================== Exercise Logic ==================
exercise_running = False

def choose_exercise(hr, spo2, bp_sys):
    """Decide exercise based on vitals."""
    if hr > 120 or spo2 < 90 or bp_sys > 160:
        return "Rest now. Take deep breaths."
    elif 80 <= hr <= 100 and 95 <= spo2 <= 100 and 100 <= bp_sys <= 140:
        return "Do 5 hand flex and release exercises."
    elif hr < 60:
        return "Gently move your wrist in circles."
    else:
        return "Do slow finger stretches."

def start_exercise():
    global exercise_running
    exercise_running = True
    label_exercise.config(text="Exercise started ✅")
    speak(f"{PATIENT_NAME}, your exercise has started.")

def stop_exercise():
    global exercise_running
    exercise_running = False
    label_exercise.config(text="Exercise stopped ⛔")
    speak(f"{PATIENT_NAME}, your exercise has stopped.")

def send_sos():
    speak(f"Emergency alert activated for {PATIENT_NAME}. Contacting doctor now.")
    messagebox.showerror("🚨 SOS ALERT", "Emergency! Contacting medical personnel.")

btn_start.config(command=start_exercise)
btn_stop.config(command=stop_exercise)
btn_sos.config(command=send_sos)

# ================== Vitals Update Loop ==================
def update_vitals():
    try:
        if arduino:
            line = arduino.readline().decode("utf-8").strip()
        else:
            # DEMO mode values
            line = f"{70+int(time.time())%30},{95+int(time.time())%5},{120+int(time.time())%40}"

        if line:
            parts = line.split(",")
            if len(parts) >= 3:  # Expecting HR, SpO2, BP
                hr = int(parts[0])
                spo2 = int(parts[1])
                bp_sys = int(parts[2])
                bp_dia = 80  # placeholder if Arduino only sends systolic

                # Update GUI
                label_hr.config(text=f"Heart Rate: {hr} bpm")
                label_spo2.config(text=f"SpO2: {spo2} %")
                label_bp.config(text=f"Blood Pressure: {bp_sys}/{bp_dia} mmHg")

                # Log data
                with open(csv_file, mode="a", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([time.strftime("%H:%M:%S"), hr, spo2, bp_sys, bp_dia])

                # If exercise running → give voice prompts
                if exercise_running:
                    exercise = choose_exercise(hr, spo2, bp_sys)
                    label_exercise.config(text=f"Exercise: {exercise}")
                    speak(f"{PATIENT_NAME}, {exercise}")

                # Alerts for dangerous vitals
                if hr > 130:
                    messagebox.showwarning("Alert", "High Heart Rate detected!")
                    speak("Warning. Your heart rate is too high.")
                if spo2 < 85:
                    messagebox.showwarning("Alert", "Low Oxygen Level detected!")
                    speak("Warning. Your oxygen level is too low.")
                if bp_sys > 170:
                    messagebox.showwarning("Alert", "High Blood Pressure detected!")
                    speak("Warning. Your blood pressure is too high.")

    except Exception as e:
        print("Error:", e)

    # Repeat every 2 seconds
    root.after(2000, update_vitals)

# Start monitoring
update_vitals()
speak("Vitals monitoring system started.")
root.mainloop()
