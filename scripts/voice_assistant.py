
import speech_recognition as sr
import datetime
import webbrowser
import os

# recognizer
r = sr.Recognizer()

# WINDOWS VOICE FUNCTION (always produces sound)
def speak(text):
    print("Robot:", text)
    os.system(f'powershell -Command "Add-Type –AssemblyName System.Speech; '
              f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\');"')

# listen function
def listen():
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except:
        speak("Sorry I did not understand")
        return ""

# start assistant
speak("Voice assistant started")

while True:

    command = listen()

    if "hello" in command:
        speak("Hello Chandu")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")

    elif "exit" in command:
        speak("Goodbye Chandu")
        break

