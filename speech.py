import speech_recognition as sr

def listen():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")

            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

            text = r.recognize_google(audio)
            print("You:", text)

            return text.lower()

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        return "internet issue"

    except Exception as e:
        print("Error:", e)
        return ""


# ===================== emotion.py =====================
from textblob import TextBlob

def detect_emotion(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "happy"
    elif polarity < 0:
        return "sad"
    else:
        return "neutral"