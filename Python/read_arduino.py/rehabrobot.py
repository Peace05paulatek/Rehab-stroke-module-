import time
import win32com.client

class RehabRobot:
    def __init__(self):
        self.engine = win32com.client.Dispatch("SAPI.SpVoice")

        # Exercises & Motivation
        self.exercises = [
            "Raise your arm slowly and hold for five seconds.",
            "Rotate your wrist gently in a circular motion.",
            "Open and close your fingers repeatedly.",
            "Stretch your arm forward as far as you can.",
            "Relax your arm and take a deep breath."
        ]

        self.motivation = [
            "You're doing great, keep going!",
            "Fantastic effort! Stay strong!",
            "You're stronger than you think.",
            "Amazing progress, keep it up!",
            "Yes! That's the way to do it."
        ]

    def speak(self, text, pause=2):
        """Speaks text with a pause afterward."""
        print(f"Robot says: {text}")
        try:
            self.engine.Speak(text)
        except Exception as e:
            print(f"TTS Error: {e}")
        time.sleep(pause)

    def start_rehab(self):
        # Introduction
        self.speak("Rehabilitation exercises have begun. Follow my instructions.", pause=0)

        # Exercises with motivation
        for i, exercise in enumerate(self.exercises):
            self.speak(f"Exercise {i+1}: {exercise}", pause=2)
            if i < len(self.motivation):
                self.speak(self.motivation[i], pause=2)

        # Outro
        self.speak("Well done! You have completed today's rehabilitation exercises.", pause=0)


if __name__ == "__main__":
    robot = RehabRobot()
    robot.start_rehab()