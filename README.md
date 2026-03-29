# 🧘‍♂️ Real-time WebCam Posture Monitor

An intelligent, real-time posture tracking application built with **Python**, **OpenCV**, and **MediaPipe**. This application helps you maintain a healthy sitting posture by utilizing your webcam to continuously monitor your position. If you start slouching for an extended period, it automatically alerts you to sit up straight!

---

## 🚀 Features

- **Real-Time Landmark Detection:** Accurately tracks facial and shoulder movements simultaneously using MediaPipe Pose.
- **Personalized Calibration:** Easily set your ideal "baseline posture" tailored directly to your seating arrangement setup.
- **Smart Debounce System:** Avoids false positives by ensuring an alert is only triggered if you slouch consistently for over **3 seconds**.
- **Audio & Visual Alerts:** Receive an immediate on-screen colored alert (from Green to Red) and a soft system beep if you lean too far forward or begin to slouch. 
- **Lightweight & Fast:** Runs efficiently without needing high-end GPUs, keeping your computer resources free.

---

## 🧠 How It Works

This application utilizes a custom geometric approach instead of a highly complex 3D rendering to achieve high performance!
1. **Detection:** The camera captures your video feed and uses MediaPipe to identify specific body coordinates—your **Nose**, **Left Shoulder**, and **Right Shoulder**.
2. **Measurement:** It calculates a dynamic vertical distance between your nose and the midpoint of your two shoulders.
3. **Calibration:** When you press `c`, the application captures your "Good Posture" vertical distance and saves it as a baseline!
4. **Monitoring:** If your current vertical distance shrinks below **85%** of your baseline (indicating that you are leaning forward or collapsing your spine), the system tags you as `SLOUCHING DETECTED`.

---

## 🛠️ Prerequisites

Ensure you have Python installed (preferably version 3.8+). You'll need the following libraries to run this tool:
- `opencv-python`
- `mediapipe`
- `numpy`

You can install all necessary prerequisites via pip:
```bash
pip install opencv-python mediapipe numpy
```

---

## 💻 Setup and Usage

1. **Clone/Download** the repository containing the `posture_monitor.py` script.
2. Open your terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python posture_monitor.py
   ```
4. **Allow Camera Access** when prompted.
5. A window will open showing your webcam feed.
   
---

## 🎮 Controls
* **Calibration:** Sit up nice and straight with your best posture, then press the `c` key. You will hear a short beep acknowledging your baseline has been registered.
* **Quit:** Press the `q` key at any time to close the window and gracefully exit the application.

---

## 🎯 About The Output

Once you have calibrated:
* A **🟢 Green "GOOD POSTURE"** label assures you that everything is fine.
* A **🔴 Red "SLOUCHING DETECTED"** label appears as an immediate visual warning when you lean in.
* If the red label stays on your screen for **> 3 seconds**, your computer will produce continuous warning beeps until you correct your posture!

Stay healthy and sit up straight! 🚀
