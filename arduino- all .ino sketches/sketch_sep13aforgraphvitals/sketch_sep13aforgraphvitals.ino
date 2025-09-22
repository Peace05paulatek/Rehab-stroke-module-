void setup() {
  Serial.begin(9600);
}

void loop() {
  int heartRate = random(60, 100);     // Heart rate (60–100 bpm)
  int spo2 = random(92, 99);           // SpO2 (92–99 %)
  int systolic = random(110, 130);     // BP systolic (110–130)

  // Send plain numbers for Python
  Serial.print(heartRate);
  Serial.print(",");
  Serial.print(spo2);
  Serial.print(",");
  Serial.println(systolic);

  delay(1000); // update every second
}
