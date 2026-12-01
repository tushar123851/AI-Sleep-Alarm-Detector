 <div align="center">

# 🌙 AI SLEEP ALARM DETECTOR

### Real-Time Drowsiness Detection Using AI & Computer Vision

<a href="https://ai-sleep-alarm-detector-inukfu62bgzgzu2jj9kgwr.streamlit.app/">
  <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Open_Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo">
</a>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=00C9FF&center=true&vCenter=true&width=700&lines=AI+Powered+Sleep+Detection;Real-Time+Eye+Tracking;Computer+Vision+with+MediaPipe;Smart+Alarm+Monitoring+System" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Face_Mesh-00A98F?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)

<br/>

**An AI-powered application that monitors eye movements, detects prolonged eye closure, tracks blinks and activates an alarm using real-time computer vision.**

<br/>

<a href="https://ai-sleep-alarm-detector-inukfu62bgzgzu2jj9kgwr.streamlit.app/">
  **🌐 Try Live Application**
</a>
&nbsp; • &nbsp;
<a href="https://github.com/tushar123851/AI-Sleep-Alarm-Detector">
  **⭐ GitHub Repository**
</a>

</div>

---

## 📌 Table of Contents

- [🌟 About the Project](#-about-the-project)
- [🚀 Live Application](#-live-application)
- [✨ Key Features](#-key-features)
- [🧰 Technologies Used](#-technologies-used)
- [🧠 How It Works](#-how-it-works)
- [📊 Dashboard Metrics](#-dashboard-metrics)
- [📸 Project Preview](#-project-preview)
- [📁 Project Structure](#-project-structure)
- [⚙️ Installation and Setup](#️-installation-and-setup)
- [☁️ Streamlit Cloud Deployment](#️-streamlit-cloud-deployment)
- [🔬 Eye Aspect Ratio](#-eye-aspect-ratio-ear)
- [🧪 Testing Checklist](#-testing-checklist)
- [⚠️ Limitations](#️-limitations)
- [🔮 Future Enhancements](#-future-enhancements)
- [💡 Skills Demonstrated](#-skills-demonstrated)
- [👨‍💻 About the Developer](#-about-the-developer)

---

## 🌟 About the Project

**AI Sleep Alarm Detector** is a real-time Artificial Intelligence and Computer Vision project developed using Python, OpenCV, MediaPipe and Streamlit.

The main objective is to monitor a person's eyes through a webcam and identify prolonged eye closure using the **Eye Aspect Ratio (EAR)** technique.

The application uses facial landmark detection to identify eye coordinates, calculate eye openness, track blinking activity and monitor eye-closure duration.

When the configured sleepiness condition is detected, the application changes its detection status and activates an alarm.

The project provides a web-based dashboard with live webcam processing and real-time detection statistics.

### 🎯 Project Objectives

- Detect faces and facial landmarks using MediaPipe.
- Monitor eye movements through webcam video.
- Calculate Eye Aspect Ratio (EAR).
- Detect and count eye blinks.
- Identify prolonged eye closure.
- Monitor sleepiness-related events.
- Activate an alarm when the configured condition is reached.
- Display live monitoring information through a web dashboard.

---

## 🚀 Live Application

<details>
<summary><strong>Click to view live application details</strong></summary>

### 🌐 AI Sleep Alarm Detector — Streamlit Cloud

**Live Application:**

https://ai-sleep-alarm-detector-inukfu62bgzgzu2jj9kgwr.streamlit.app/

**How to use:**

1. Open the live application.
2. Allow browser webcam permission.
3. Enable alarm sound if required.
4. Start the webcam.
5. Keep your face visible in front of the camera.
6. Observe live eye detection and dashboard statistics.
7. Test the alarm when the configured sleepiness condition is detected.

</details>

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📷 Live Webcam | Real-time browser webcam streaming |
| 🧠 Face Mesh Detection | Facial landmark detection using MediaPipe |
| 👁️ Eye Detection | Extracts important eye coordinates |
| 📊 EAR Calculation | Calculates left, right and average EAR |
| 🔄 Blink Detection | Tracks eye blink events |
| 😴 Sleepiness Detection | Identifies prolonged eye closure |
| 🔔 Alarm System | Activates an alarm when sleeping status is detected |
| 📈 Live Statistics | Displays detection status, EAR and sleep events |
| 🎛️ Detection Controls | Enable, disable and reset detection |
| 🔊 Audio Alert | Plays the original alarm audio in the browser |
| 🌐 Cloud Deployment | Accessible through Streamlit Community Cloud |

---

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| OpenCV | Image processing and computer vision |
| MediaPipe | Facial landmark detection |
| NumPy | Numerical calculations |
| Streamlit | Interactive web application |
| Streamlit WebRTC | Browser webcam video streaming |
| PyAV | Video frame processing |
| Pandas | Data handling |
| FastAPI | Original backend application |
| Uvicorn | ASGI server |
| Pygame | Audio playback in the original backend |
| HTML & CSS | Web interface styling |

---

## 🧠 How It Works

The application follows a computer vision pipeline:

```mermaid
flowchart TD
    A["📷 Webcam Input"] --> B["Video Frame Capture"]
    B --> C["OpenCV Image Processing"]
    C --> D["MediaPipe Face Mesh"]
    D --> E["Extract Eye Landmarks"]
    E --> F["Calculate Eye Aspect Ratio"]
    F --> G["Sleep Detection Logic"]
    G --> H{"Prolonged Eye Closure?"}
    H -->|No| I["AWAKE / Blink Tracking"]
    H -->|Yes| J["😴 SLEEPING Status"]
    J --> K["🔔 Activate Alarm"]
    I --> L["📊 Update Dashboard"]
    K --> L
    L --> M["Live Streamlit Dashboard"]
```

### 1. Webcam Capture

The application receives live webcam frames through browser-based WebRTC streaming.

### 2. Face Detection

MediaPipe Face Mesh detects facial landmarks and provides coordinates for facial regions.

### 3. Eye Landmark Extraction

The application extracts selected landmarks around the left and right eyes.

### 4. EAR Calculation

The Eye Aspect Ratio measures the relationship between vertical and horizontal eye distances.

### 5. Blink Detection

The system monitors eye closure and reopening to count blink events.

### 6. Sleepiness Detection

The detector evaluates eye closure over a configured duration rather than treating every blink as sleep.

### 7. Alarm Activation

When the configured sleeping condition is reached, the alarm status changes and the browser alarm can be activated.

### 8. Dashboard Monitoring

Streamlit displays live detection information, eye measurements and monitoring statistics.

---

## 📊 Dashboard Metrics

| Metric | Description |
|---|---|
| Detection Status | Current eye detection state |
| Eye Aspect Ratio | Average EAR measurement |
| Left EAR | Left eye measurement |
| Right EAR | Right eye measurement |
| Blink Count | Total detected blinks |
| Sleep Events | Number of detected sleep events |
| Alarm Status | Current alarm state |

---

## 📸 Project Preview

Add your actual application screenshot to the `assets` folder.

Recommended filename:

`dashboard-preview.png`

```html
<p align="center">
  <img src="assets/dashboard-preview.png"
       alt="AI Sleep Alarm Detector Dashboard"
       width="100%">
</p>
```

<p align="center">
  <i>Live webcam monitoring, eye landmark detection and real-time sleep detection dashboard.</i>
</p>

---

## 📁 Project Structure

```text
AI-Sleep-Alarm-Detector/
│
├── app.py
├── streamlit_app.py
│
├── requirements.txt
├── requirements-fastapi.txt
├── packages.txt
│
├── detector/
│   ├── camera.py
│   ├── face_detector.py
│   ├── eye_detector.py
│   ├── sleep_detector.py
│   └── alarm.py
│
├── utils/
│   ├── config.py
│   └── logger.py
│
├── static/
│   └── audio/
│       └── alarm.mp3
│
├── templates/
│   └── index.html
│
├── assets/
│   └── dashboard-preview.png
│
└── README.md
```

---

## ⚙️ Installation and Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/tushar123851/AI-Sleep-Alarm-Detector.git
```

### Step 2: Navigate to Project Folder

```bash
cd AI-Sleep-Alarm-Detector
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Streamlit Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 6: Run Streamlit Application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

---

## ☁️ Streamlit Cloud Deployment

This project is deployed using **Streamlit Community Cloud**.

### Deployment Configuration

| Setting | Value |
|---|---|
| Repository | `tushar123851/AI-Sleep-Alarm-Detector` |
| Branch | `main` |
| Main file | `streamlit_app.py` |
| Python Version | Python 3.11 |
| Requirements | `requirements.txt` |

### Required Deployment Files

**requirements.txt**

Contains the Streamlit, WebRTC, OpenCV, MediaPipe and other Python dependencies.

**packages.txt**

Contains required Linux system libraries:

```text
libgl1
libglib2.0-0
```

### Live Deployment

<a href="https://ai-sleep-alarm-detector-inukfu62bgzgzu2jj9kgwr.streamlit.app/">
  <img src="https://img.shields.io/badge/OPEN_LIVE_APPLICATION-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Open Live Application">
</a>

---

## 🔬 Eye Aspect Ratio (EAR)

The Eye Aspect Ratio is a computer vision measurement used to estimate whether an eye is open or closed.

### EAR Formula

\[
EAR = \frac{\|p_2-p_6\|+\|p_3-p_5\|}{2\|p_1-p_4\|}
\]

Where:

- \(p_1,p_2,p_3,p_4,p_5,p_6\) represent six eye landmark points.
- Vertical distances represent eye opening.
- Horizontal distance represents eye width.

A lower EAR value generally indicates a more closed eye.

The detector uses a configured EAR threshold and eye-closure duration to determine the detection state.

---

## 🧪 Testing Checklist

- [ ] Application starts successfully.
- [ ] Browser webcam permission works.
- [ ] Live video appears.
- [ ] Face mesh is detected.
- [ ] Eye landmarks are detected.
- [ ] EAR values update.
- [ ] Blink counter updates.
- [ ] Sleepiness state changes under the configured condition.
- [ ] Alarm activates when required.
- [ ] Detection controls work.
- [ ] Reset statistics works.
- [ ] Browser audio works after user interaction.

---

## ⚠️ Limitations

- Detection quality depends on lighting and camera positioning.
- Glasses, face occlusion and head movement may affect landmark detection.
- EAR thresholds may require individual calibration.
- Normal eye closure can sometimes be confused with sleepiness.
- Browser audio playback may require initial user interaction.
- This project does not medically establish whether a person is asleep.

**Safety Note:** This is an educational computer vision project, not a medical device or a validated driver-safety system. It must not be relied upon as the sole protection against drowsiness while driving or operating machinery.

---

## 🔮 Future Enhancements

- [ ] Personalized EAR calibration.
- [ ] Adjustable EAR threshold.
- [ ] Configurable sleep-duration settings.
- [ ] Historical EAR visualization.
- [ ] Blink-frequency analysis.
- [ ] CSV and PDF report generation.
- [ ] Improved low-light detection.
- [ ] Automatic webcam reconnection.
- [ ] Advanced temporal machine learning model.
- [ ] Automated testing and improved deployment.

---

## 💡 Skills Demonstrated

- Python Programming
- Artificial Intelligence Fundamentals
- Computer Vision
- OpenCV
- MediaPipe Face Mesh
- Facial Landmark Detection
- NumPy
- Eye Aspect Ratio Calculation
- Real-Time Video Processing
- Streamlit Application Development
- WebRTC Integration
- FastAPI Development
- Dashboard Development
- Audio Alert Integration
- Modular Project Architecture
- Cloud Deployment

---

## 👨‍💻 About the Developer

<div align="center">

### Tushar Vala

**Data Analyst | AI/ML Developer | Data Scientist**

Interested in Artificial Intelligence, Machine Learning, Deep Learning, Natural Language Processing, Generative AI and real-world Python applications.

<br/>

<a href="https://github.com/tushar123851">
  <img src="https://img.shields.io/badge/GitHub-tushar123851-181717?style=for-the-badge&logo=github" alt="GitHub">
</a>

<a href="https://linkedin.com/in/tushar-vala-1b7304252">
  <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn">
</a>

</div>

---

<div align="center">

## ⭐ Thank You for Visiting My Project!

**If you find this project interesting, please consider giving the repository a star.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00C9FF,100:92FE9D&height=120&section=footer" width="100%" alt="Animated footer">

**Built with ❤️ using Python, Artificial Intelligence and Computer Vision.**

</div>
