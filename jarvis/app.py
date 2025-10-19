import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes

def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print("You said:", data)
            return data
        except sr.UnknownValueError:
            print("Sorry, I couldn’t understand. Try again.")
        except sr.WaitTimeoutError:
            print("Listening timed out.")
    return ""

def tspeech(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # 0 = male, 1 = female
    engine.setProperty('rate', 130)
    engine.say(x)
    engine.runAndWait()

if __name__ == '__main__':
    data1 = sptext().lower()
    if "your name" in data1:
        tspeech("My name is Peter")
    elif data1 == "":
        tspeech("Nothing recognized, please try again.")
