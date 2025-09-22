// --- Rehab Robot Control (Exercises Only) ---

// Example: replace with actual servo/motor library
// #include <Servo.h>
// Servo gloveServo;

void setup() {
  Serial.begin(9600);
  // gloveServo.attach(9);  // Example: pin 9 for servo
  Serial.println("✅ Rehab Robot Ready. Waiting for commands...");
}

void loop() {
  listenForCommands();
}

void listenForCommands() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "CLOSE_HAND") {
      controlGlove("CLOSE");
    } else if (command == "OPEN_HAND") {
      controlGlove("OPEN");
    } else if (command == "ROTATE_WRIST") {
      controlGlove("ROTATE");
    } else if (command == "FLEX_UP") {
      controlGlove("FLEX UP");
    } else if (command == "FLEX_DOWN") {
      controlGlove("FLEX DOWN");
    } else if (command == "STOP_EXERCISE") {
      controlGlove("STOP");
    }
  }
}

void controlGlove(String action) {
  Serial.print("🤖 Actuator Command: ");
  Serial.println(action);

  // Example control logic (replace with real motor control):
  /*
  if (action == "CLOSE") {
    gloveServo.write(180);
  } else if (action == "OPEN") {
    gloveServo.write(0);
  } else if (action == "STOP") {
    gloveServo.write(90);
  }
  */
}
