void setup() {
  Serial.begin(9600);
}

void loop() {
  int sensorValue = analogRead(A0);  // Example: pretend this is vitals
  Serial.println(sensorValue);       // Send to Python
  delay(1000);  // every 1 second
}
