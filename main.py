import cv2
import numpy as np
import datetime
import pyttsx3
import speech_recognition as sr
import webbrowser

# ---------------- VOICE ENGINE ---------------- #

engine = pyttsx3.init('sapi5')

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Robot:", text)
    engine.say(text)
    engine.runAndWait()


# ---------------- SPEECH RECOGNITION ---------------- #

recognizer_voice = sr.Recognizer()

def listen():

    with sr.Microphone() as source:

        print("Listening...")
        recognizer_voice.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer_voice.listen(source, timeout=5)
        except:
            return ""

    try:
        command = recognizer_voice.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except:
        speak("Sorry I did not understand")
        return ""


# ---------------- FACE RECOGNITION ---------------- #

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer/trainer.yml')

faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

font = cv2.FONT_HERSHEY_SIMPLEX

names = ['None', 'Harika']

# ---------------- CAMERA ---------------- #

cam = cv2.VideoCapture(0)
cam.set(3, 640)
cam.set(4, 480)

flag_harika = False

speak("Robot system started")

# ---------------- MAIN LOOP ---------------- #

while True:

    ret, img = cam.read()

    if not ret:
        continue

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(30,30)
    )

    for(x,y,w,h) in faces:

        id, confidence = recognizer.predict(gray[y:y+h,x:x+w])

        if confidence < 90:

            name = names[id]

            if name == "Harika" and flag_harika == False:

                speak("Hello Harika, welcome back")
                speak("How can I help you")

                flag_harika = True

                # -------- VOICE COMMAND LOOP -------- #

                while True:

                    command = listen()

                    if command == "":
                        continue

                    if "hello" in command:
                        speak("Hello Harika")

                    elif "time" in command:
                        time = datetime.datetime.now().strftime("%H:%M")
                        speak("The time is " + time)

                    elif "open youtube" in command:
                        speak("Opening YouTube")
                        webbrowser.open("https://youtube.com")

                    elif "open google" in command:
                        speak("Opening Google")
                        webbrowser.open("https://google.com")

                    elif "exit" in command:
                        speak("Goodbye Harika")
                        break

        else:
            name = "Unknown"

        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)

        cv2.putText(img, str(name), (x+5,y-5), font, 1, (255,255,255),2)

    cv2.imshow('Robot Camera',img)

    if cv2.waitKey(10) & 0xff == 27:
        break


# ---------------- CLOSE CAMERA ---------------- #

cam.release()
cv2.destroyAllWindows()