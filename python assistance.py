import speech_recognition as sr
import datetime
import pyjokes
import pyttsx3
import os
from numpy.distutils.system_info import language_map

engine=pyttsx3.init()
engine.setProperty("rate",150)
def speak(text):
    print(f"Assistant:{text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)  # auto-calibrate to reduce noise
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("API unavailable or internet issue.")
        return ""

def run_assi():
    speak("Hello! How can i help you?")
    while True:
        command=listen()
        if "time" in command:
            current_time=datetime.datetime.now().strftime("%I:%M:%p")
            speak(f"The time is{current_time}")
        elif "date" in command:
            current_date=datetime.date.today().strftime("%d:%m:%y")
            speak(f"today date is:{current_date}")
        elif "joke" in command:
            joke=pyjokes.get_joke()
            speak(joke)
        elif "open notepad" in command:
            os.system('notepad')
        elif "open chrome" in command:
            chrome_path="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(chrome_path)
        elif "open whatsapp" in command:
            os.system("start shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App")

        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        else:
            speak("I didn't understand. please try again")
run_assi()

