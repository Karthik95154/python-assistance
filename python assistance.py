import speech_recognition as sr
import datetime
import pyjokes
import pyttsx3
import os
import time

def speak(text):
    engine = pyttsx3.init('sapi5')  # Reinitialize engine for each call
    engine.setProperty("rate", 140)
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)  # Prevent clipping

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language='en-IN')
            print(f"You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
        except sr.RequestError:
            speak("Looks like there’s a network issue.")
    return ""

def run_assi():
    speak("Hello ! What would you like me to do?")
    fail_count = 0

    while True:
        command = listen()

        if not command:
            fail_count += 1
            if fail_count >= 3:
                speak("Try saying 'what's the time?', 'open Chrome', or 'tell me a joke'.")
                fail_count = 0
            else:
                speak("I didn't understand. Please try again.")
            continue

        fail_count = 0  # Reset on successful recognition

        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}. Do you also want the date?")
        elif "date" in command:
            current_date = datetime.date.today().strftime("%d-%m-%Y")
            speak(f"Today's date is {current_date}.")
        elif "joke" in command:
            joke = pyjokes.get_joke()
            speak(joke)
        elif "open notepad" in command:
            speak("Opening Notepad.")
            os.system('notepad')
        elif "open chrome " in command:
            chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            speak("Launching Chrome.")
            os.startfile(chrome_path)
        elif "open whatsapp" in command:
            speak("Opening WhatsApp Desktop.")
            os.system("start shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App")
        elif "exit" in command or "quit" in command:
            speak("Goodbye! Have a great day, Karthik.")
            break
        else:
            speak("Hmm, I didn't get that. Try asking me to open Notepad, Chrome, or tell a joke.")

run_assi()