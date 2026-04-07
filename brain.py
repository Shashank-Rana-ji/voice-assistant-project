from speak import speak
from emotion import detect_emotion
import webbrowser
from api_handler import get_weather, get_joke
import sys

history = []

def process(command):
    if not command:
        speak("Kuch samajh nahi aaya")
        return

    print("Processing:", command)
    history.append(command)

    emotion = detect_emotion(command)

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "weather" in command:
        speak(get_weather())

    elif "joke" in command:
        speak(get_joke())

    elif emotion == "sad":
        speak("Bhai tension mat le, sab theek ho jayega")

    elif emotion == "happy":
        speak("Lagta hai aaj mood mast hai")

    elif "exit" in command:
        speak("Goodbye bhai")
        sys.exit()

    elif "how are you" in command:
        speak("Main badhiya hoon bhai")

    elif "hello" in command:
        speak("Hello bhai")

    else:
        speak("Samajh nahi aaya bhai")
