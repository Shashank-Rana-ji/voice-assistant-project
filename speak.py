import pyttsx3

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1)

        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)

        print("Assistant:", text)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("Speech Error:", e)
