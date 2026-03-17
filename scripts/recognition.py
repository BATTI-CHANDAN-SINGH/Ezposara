
import cv2
import numpy as np
import pyttsx3

# ---------------- VOICE ENGINE ----------------

engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Robot:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- FACE RECOGNITION SETUP ----------------

confidence_threshold = 90

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer/trainer.yml')

faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

font = cv2.FONT_HERSHEY_SIMPLEX

# ID Mapping
# 1 → Chandhu
# 2 → Yashu
names = ['None', 'Chandhu', 'Yashu']

# ---------------- CAMERA ----------------

cam = cv2.VideoCapture(0)
cam.set(3, 640)
cam.set(4, 480)

flag_chandhu = False
flag_yashu = False

# ---------------- MAIN LOOP ----------------

while True:

    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(30,30),
    )

    for(x,y,w,h) in faces:

        id, confidence = recognizer.predict(gray[y:y+h,x:x+w])

        if confidence < confidence_threshold:

            if id < len(names):
                name = names[id]
            else:
                name = "Unknown"

            # Greeting Chandhu
            if name == "Chandhu" and not flag_chandhu:
                speak("Face recognized. Welcome Chandhu to the smart robot system.")
                flag_chandhu = True

            # Greeting Yashu
            if name == "Yashu" and not flag_yashu:
                speak("Face recognized. Welcome Yashu to the smart robot system.")
                flag_yashu = True

            confidence_text = " {0}%".format(round(100 - confidence))

        else:
            name = "Unknown"
            confidence_text = " {0}%".format(round(100 - confidence))

        # Draw rectangle
        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)

        # Show name
        cv2.putText(img,str(name),(x+5,y-5),font,1,(255,255,255),2)

        # Show confidence
        cv2.putText(img,str(confidence_text),(x+5,y+h-5),font,1,(255,255,0),1)

    cv2.imshow('Face Recognition',img)

    # Press ESC to exit
    if cv2.waitKey(10) & 0xff == 27:
        break

print("Exiting Program")

cam.release()
cv2.destroyAllWindows()

