# 🤖 Ezposara AI Robot

## 🚀 Overview

Ezposara AI Robot is an AI-powered robotic system designed to prevent impersonation in examinations and voting systems through real-time identity verification and intelligent monitoring.

It integrates computer vision, voice interaction, and autonomous navigation to create a secure and smart authentication system.

---

## 💡 Project Description

Developed an AI-powered robotic system to prevent impersonation in examinations and voting through real-time identity verification and intelligent monitoring.

* **Tech:** Raspberry Pi 5, Linux, Python, OpenCV, Microphone, Sensors
* **Tasks:** Built a real-time face recognition pipeline using OpenCV, implemented a voice assistant for command-based interaction, designed identity verification workflow, and integrated autonomous navigation using sensor inputs
* **Summary:** Achieved ~90%+ face recognition accuracy with real-time processing, enabling secure identity authentication, voice-controlled interaction, and continuous surveillance in sensitive environments

---

## 🔥 Key Features

* 🎯 Real-time Face Recognition (≈90%+ accuracy)
* 🗣️ Voice Assistant for command-based interaction
* 🔐 Secure Identity Verification Workflow
* 🤖 Autonomous Navigation using sensor inputs
* 📹 Continuous Monitoring & Surveillance

---

## 🛠️ Tech Stack

* **Hardware:** Raspberry Pi 5, Microphone, Sensors
* **Software:** Linux, Python
* **Libraries & Tools:** OpenCV, Speech Recognition, Text-to-Speech

---

## ⚙️ How It Works

1. **Face Detection & Recognition**

   * Captures live video feed
   * Detects and recognizes faces using OpenCV
   * Matches with stored dataset for identity verification

2. **Voice Assistant**

   * Accepts voice commands via microphone
   * Processes commands using speech recognition
   * Responds using text-to-speech engine

3. **Identity Verification Workflow**

   * Validates user identity in real-time
   * Flags unauthorized individuals

4. **Autonomous Navigation**

   * Uses sensors to move and avoid obstacles
   * Enables continuous monitoring of the environment

---

## 📂 Project Structure

```
Ezposara-AI-Robot/
│── dataset/                # Face dataset
│── trainer/                # Trained model files
│── scripts/
│   ├── face_dataset.py
│   ├── trainer.py
│   ├── recognizer.py
│   ├── voice_assistant.py
│── utils/                  # Helper functions
│── main.py                 # Main execution file
│── requirements.txt
│── README.md
```

---

## ▶️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Ezposara-ai-robot.git
cd Ezposara-ai-robot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\\Scripts\\activate    # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Project

```bash
python main.py
```

---

## 📊 Results

* Achieved ~90%+ accuracy in face recognition
* Real-time identity verification with minimal latency
* Smooth voice-controlled interaction
* Reliable continuous monitoring system

---

## 🎯 Use Cases

* 🏫 Examination Hall Monitoring
* 🗳️ Secure Voting Systems
* 🏢 Restricted Area Surveillance
* 🔐 Identity Authentication Systems

---

## 🚧 Future Improvements

* Improve accuracy using deep learning models (e.g., FaceNet, Dlib)
* Cloud-based identity database
* Mobile app integration
* Multi-user voice recognition

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Developed by **Chandhan Singh**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
