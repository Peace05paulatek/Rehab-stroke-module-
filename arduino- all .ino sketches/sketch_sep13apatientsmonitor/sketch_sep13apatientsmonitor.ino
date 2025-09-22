void setup() {
  Serial.begin(9600);
}

void loop() {
  int heartRate = random(60, 100);
  int spo2 = random(92, 99);
  int systolic = random(110, 130);
  int respiration = random(12, 20);

  Serial.print("HR=");
  Serial.print(heartRate);
  Serial.print(",SpO2=");
  Serial.print(spo2);
  Serial.print(",BP=");
  Serial.print(systolic);
  Serial.print(",Resp=");
  Serial.println(respiration);

  delay(1000); // send once per second
}
