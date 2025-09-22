void setup() {
  Serial.begin(9600);
}

void loop() {
  // Simulate heart rate (between 60–100 bpm)
  int heartRate = random(60, 100);

  // Simulate oxygen saturation (SpO₂ between 92–99%)
  int spo2 = random(92, 99);

  // Simulate blood pressure (systolic/diastolic)
  int systolic = random(110, 130);
  int diastolic = random(70, 85);

  // Send data in one line, comma-separated
  Serial.print("HR:");
  Serial.print(heartRate);
  Serial.print(",SpO2:");
  Serial.print(spo2);
  Serial.print(",BP:");
  Serial.print(systolic);
  Serial.print("/");
  Serial.println(diastolic);

  delay(1000); // update every second
}
